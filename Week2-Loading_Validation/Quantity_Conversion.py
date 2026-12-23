import pandas as pd
import os
import glob

# Folder locations
input_folder = "Input"
output_folder = "Output"

# Quantity conversion factors
conversion_factors = {
    "kg": 1,
    "crates": 15,
    "qtl": 100
}

# Personal information columns to remove
sensitive_columns = [
    "PARTY_NAME",
    "MOBILE",
    "VILLAGE"
]

# Find all monthly CSV files
csv_files = sorted(
    glob.glob(os.path.join(input_folder, "*.csv"))
)

if len(csv_files) != 12:
    raise ValueError(
        f"Expected 12 monthly files, but found {len(csv_files)}."
    )

# Read all files
monthly_data = {}

for file in csv_files:
    monthly_data[file] = pd.read_csv(file)

# Collect farmer codes across all 12 files
all_farmer_codes = set()

for df in monthly_data.values():

    if "PARTY_CODE" not in df.columns:
        raise ValueError("PARTY_CODE column is missing.")

    codes = df["PARTY_CODE"].dropna().astype(str).str.strip()

    for code in codes:
        if code.upper().startswith("F"):
            all_farmer_codes.add(code)

# Create one consistent anonymous code mapping
farmer_mapping = {
    code: f"F{i:03d}"
    for i, code in enumerate(sorted(all_farmer_codes), start=1)
}

# Create output folder if required
os.makedirs(output_folder, exist_ok=True)

total_rows = 0
total_converted_rows = 0

# Process each monthly file
for file, df in monthly_data.items():

    # Standardize quantity unit for conversion
    units = df["UNIT"].astype("string").str.strip().str.lower()

    # Convert quantity to numeric
    quantities = pd.to_numeric(df["QTY"], errors="coerce")

    # Identify unsupported units
    unknown_units = (
        units.notna() & ~units.isin(conversion_factors)
    )

    if unknown_units.any():
        raise ValueError(
            f"Unsupported quantity units found in {os.path.basename(file)}."
        )

    # Convert all quantities into kilograms
    converted_qty_kg = (
        quantities * units.map(conversion_factors)
    )

    # Store standardised quantity in original QTY column
    df["QTY"] = converted_qty_kg

    # Standardise unit name
    df["UNIT"] = "Kg"

    # Replace farmer identifiers
    party_codes = df["PARTY_CODE"].astype("string").str.strip()

    df["PARTY_CODE"] = party_codes.map(
        lambda code: (
            farmer_mapping.get(code, code)
            if pd.notna(code)
            else code
        )
    )

    # Remove personal information
    df = df.drop(
        columns=sensitive_columns,
        errors="ignore"
    )

    # Save processed file
    filename = os.path.basename(file)

    output_path = os.path.join(
        output_folder,
        filename
    )

    df.to_csv(output_path, index=False)

    total_rows += len(df)
    total_converted_rows += quantities.notna().sum()

    print("Processed:", filename)

# Final processing summary
print("\nPROCESSING COMPLETED")
print("--------------------")
print("Monthly files processed:", len(csv_files))
print("Total transaction rows:", total_rows)
print("Distinct farmer identifiers anonymised:", len(farmer_mapping))
print("Rows with numeric quantities:", total_converted_rows)
print("Personal information columns removed.")
print("Output files saved successfully.")

# AUTOMATED OUTPUT VALIDATION

print("\nSTARTING OUTPUT VALIDATION")
print("--------------------------")

total_checked_rows = 0
validation_errors = 0

for input_file in csv_files:

    filename = os.path.basename(input_file)
    output_file = os.path.join(output_folder, filename)

    original_df = pd.read_csv(input_file)
    clean_df = pd.read_csv(output_file)

    # Check 1: Row counts must match
    if len(original_df) != len(clean_df):
        print("FAILED: Row count mismatch.")
        validation_errors += 1

    # Check 2: All output units must be Kg
    if not clean_df["UNIT"].astype("string").str.strip().str.lower().eq("kg").all():
        print("FAILED: Non-standard unit found.")
        validation_errors += 1

    # Check 3: Personal information must be removed
    remaining_sensitive = [
        col for col in sensitive_columns
        if col in clean_df.columns
    ]

    if remaining_sensitive:
        print("FAILED: Personal information column remains.")
        validation_errors += 1

    # Check 4: Verify quantities against original data
    original_units = (
        original_df["UNIT"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    original_quantities = pd.to_numeric(
        original_df["QTY"],
        errors="coerce"
    )

    expected_kg = (
        original_quantities
        * original_units.map(conversion_factors)
    )

    actual_kg = pd.to_numeric(
        clean_df["QTY"],
        errors="coerce"
    )

    correct_conversion = (
        (expected_kg.isna() & actual_kg.isna())
        | ((expected_kg - actual_kg).abs() < 0.000001)
    )

    if not correct_conversion.all():
        print("FAILED: Quantity conversion mismatch.")
        validation_errors += 1

    total_checked_rows += len(clean_df)

print("\nVALIDATION SUMMARY")
print("------------------")
print("Output files checked:", len(csv_files))
print("Total rows checked:", total_checked_rows)
print("Validation errors:", validation_errors)

if validation_errors == 0 and len(csv_files) == 12:
    print("RESULT: ALL CHECKS PASSED")
else:
    print("RESULT: REVIEW REQUIRED")
    # FARMER ANONYMISATION VERIFICATION

print("\nFARMER ANONYMISATION VERIFICATION")
print("---------------------------------")

verification_errors = 0
verified_farmer_codes = set()

for output_file in sorted(
    glob.glob(os.path.join(output_folder, "*.csv"))
):

    check_df = pd.read_csv(output_file)

    # Identify farmer codes in processed data
    farmer_codes = (
        check_df["PARTY_CODE"]
        .dropna()
        .astype(str)
        .str.strip()
    )

    farmer_codes = farmer_codes[
        farmer_codes.str.match(r"^F\d{3}$")
    ]

    verified_farmer_codes.update(farmer_codes)

# Check 1: Number of anonymous farmer codes
if len(verified_farmer_codes) != len(farmer_mapping):
    print("FAILED: Farmer code count mismatch.")
    verification_errors += 1

# Check 2: Anonymous codes must be unique
if len(verified_farmer_codes) != len(set(verified_farmer_codes)):
    print("FAILED: Duplicate anonymous codes found.")
    verification_errors += 1

# Check 3: All generated codes must follow the expected format
if any(
    not code.startswith("F")
    for code in verified_farmer_codes
):
    print("FAILED: Unexpected farmer code format.")
    verification_errors += 1

print("Anonymous farmer codes found:", len(verified_farmer_codes))
print("Original farmer identifiers mapped:", len(farmer_mapping))
print("Verification errors:", verification_errors)

if verification_errors == 0:
    print("RESULT: FARMER CODE FORMAT CHECK PASSED")
else:
    print("RESULT: REVIEW REQUIRED")
    # FARMER CODE CONSISTENCY CHECK

print("\nFARMER CODE CONSISTENCY CHECK")
print("-----------------------------")

consistency_errors = 0
total_records_verified = 0

for input_file in csv_files:

    filename = os.path.basename(input_file)
    output_file = os.path.join(output_folder, filename)

    original_df = pd.read_csv(input_file)
    clean_df = pd.read_csv(output_file)

    # Recreate the expected anonymised codes
    original_codes = (
        original_df["PARTY_CODE"]
        .astype("string")
        .str.strip()
    )

    expected_codes = original_codes.map(
        lambda code: (
            farmer_mapping.get(code, code)
            if pd.notna(code)
            else code
        )
    )

    actual_codes = (
        clean_df["PARTY_CODE"]
        .astype("string")
        .str.strip()
    )

    # Compare original and processed identifiers
    codes_match = (
        expected_codes.fillna("__MISSING__")
        == actual_codes.fillna("__MISSING__")
    )

    if not codes_match.all():
        print("FAILED: Code mismatch in", filename)
        consistency_errors += 1

    total_records_verified += len(clean_df)

print("\nCONSISTENCY SUMMARY")
print("-------------------")
print("Records verified:", total_records_verified)
print("Consistency errors:", consistency_errors)

if consistency_errors == 0:
    print("RESULT: FARMER CODE CONSISTENCY PASSED")
else:
    print("RESULT: REVIEW REQUIRED")
    # PRIVACY VERIFICATION

print("\nPRIVACY VERIFICATION")
print("--------------------")

privacy_errors = 0
checked_files = 0

for file in glob.glob(os.path.join(output_folder, "*.csv")):

    check_df = pd.read_csv(file)

    sensitive_found = [
        col for col in sensitive_columns
        if col in check_df.columns
    ]

    if sensitive_found:
        print("FAILED: Sensitive columns found.")
        privacy_errors += 1

    checked_files += 1

print("\nPRIVACY SUMMARY")
print("----------------")
print("Files checked:", checked_files)
print("Privacy errors:", privacy_errors)

if privacy_errors == 0 and checked_files == 12:
    print("RESULT: OUTPUT PRIVACY CHECK PASSED")
else:
    print("RESULT: REVIEW REQUIRED")
