import pandas as pd
from pathlib import Path
import re

# Automatically identify project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Input and output folders
RAW_FOLDER = PROJECT_FOLDER / "data"
REPORT_FOLDER = PROJECT_FOLDER / "data" / "reports"

# Create reports folder
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

print("Project folder:", PROJECT_FOLDER)
print("Data folder:", RAW_FOLDER)

# Check data folder
if not RAW_FOLDER.exists():
    raise FileNotFoundError(
        f"Data folder not found: {RAW_FOLDER}"
    )

# Store validation errors
results = []

# Store file reading errors
file_errors = []

# Find all CSV files
csv_files = [
    file for file in RAW_FOLDER.iterdir()
    if file.is_file()
    and file.suffix.lower() == ".csv"
]

print("\nTotal CSV files found:", len(csv_files))


# Check each CSV file
for file_path in csv_files:

    print("\nChecking:", file_path.name)

    try:

        # Read CSV file
        df = pd.read_csv(file_path)

        # Clean column names
        df.columns = [
            str(column).strip().upper()
            for column in df.columns
        ]

        print("Total rows:", len(df))

        # Check every row
        for index, row in df.iterrows():

            txn_no = row.get("TXN_NO", "")

            # -------------------------
            # 1. CHECK REJECT_PCT
            # -------------------------

            value = row.get("REJECT_PCT")

            if pd.notna(value) and str(value).strip() != "":

                number = pd.to_numeric(
                    pd.Series([value]),
                    errors="coerce"
                ).iloc[0]

                if pd.isna(number):

                    results.append({
                        "SOURCE_FILE": file_path.name,
                        "CSV_ROW_NUMBER": index + 2,
                        "TXN_NO": txn_no,
                        "COLUMN_NAME": "REJECT_PCT",
                        "VALUE": value,
                        "STATUS": "REVIEW",
                        "REASON": "Value is not numeric"
                    })

                else:

                    results.append({
                        "SOURCE_FILE": file_path.name,
                        "CSV_ROW_NUMBER": index + 2,
                        "TXN_NO": txn_no,
                        "COLUMN_NAME": "REJECT_PCT",
                        "VALUE": value,
                        "STATUS": "REVIEW",
                        "REASON": "Confirm whether value means percentage or crates"
                    })

            # -------------------------
            # 2. CHECK MOBILE
            # -------------------------

            mobile = row.get("MOBILE")

            if pd.notna(mobile) and str(mobile).strip() != "":

                mobile_digits = re.sub(
                    r"\D",
                    "",
                    str(mobile)
                )

                # Accept 10-digit Indian numbers
                # or 12 digits beginning with 91
                valid_mobile = (
                    len(mobile_digits) == 10
                    or (
                        len(mobile_digits) == 12
                        and mobile_digits.startswith("91")
                    )
                )

                if not valid_mobile:

                    results.append({
                        "SOURCE_FILE": file_path.name,
                        "CSV_ROW_NUMBER": index + 2,
                        "TXN_NO": txn_no,
                        "COLUMN_NAME": "MOBILE",
                        "VALUE": mobile,
                        "STATUS": "REVIEW",
                        "REASON": "Unusual mobile number length"
                    })

            # -------------------------
            # 3. CHECK TRUCK_NO
            # -------------------------

            truck = row.get("TRUCK_NO")

            if pd.notna(truck) and str(truck).strip() != "":

                truck_value = str(truck).strip()

                # Basic check: at least one letter or digit
                if not re.search(r"[A-Za-z0-9]", truck_value):

                    results.append({
                        "SOURCE_FILE": file_path.name,
                        "CSV_ROW_NUMBER": index + 2,
                        "TXN_NO": txn_no,
                        "COLUMN_NAME": "TRUCK_NO",
                        "VALUE": truck,
                        "STATUS": "REVIEW",
                        "REASON": "Unusual truck number format"
                    })

    except Exception as error:

        print("Error reading file:", error)

        file_errors.append({
            "SOURCE_FILE": file_path.name,
            "ERROR": str(error)
        })


# -------------------------
# CREATE VALIDATION REPORT
# -------------------------

report = pd.DataFrame(
    results,
    columns=[
        "SOURCE_FILE",
        "CSV_ROW_NUMBER",
        "TXN_NO",
        "COLUMN_NAME",
        "VALUE",
        "STATUS",
        "REASON"
    ]
)

# Save validation report
output_file = (
    REPORT_FOLDER / "rejection_mobile_truck_report.csv"
)

report.to_csv(output_file, index=False)


# -------------------------
# CREATE ERROR REPORT
# -------------------------

error_report = pd.DataFrame(
    file_errors,
    columns=[
        "SOURCE_FILE",
        "ERROR"
    ]
)

error_file = (
    REPORT_FOLDER / "rejection_mobile_truck_errors.csv"
)

error_report.to_csv(error_file, index=False)


# -------------------------
# FINAL SUMMARY
# -------------------------

print("\n========== VALIDATION SUMMARY ==========")

print("Total CSV files:", len(csv_files))

print("Total records requiring review:", len(report))

print("Files with reading errors:", len(file_errors))

print("\nIssues by column:")

if not report.empty:
    print(report["COLUMN_NAME"].value_counts().to_string())
else:
    print("No records requiring review.")

print("\nValidation report saved at:")
print(output_file)

print("\nError report saved at:")
print(error_file)

print("\nRejection, mobile and truck validation completed!")