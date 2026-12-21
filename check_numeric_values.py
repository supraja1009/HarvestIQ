import pandas as pd
from pathlib import Path

# Automatically identify project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Input and output folders
RAW_FOLDER = PROJECT_FOLDER / "data"
REPORT_FOLDER = PROJECT_FOLDER / "data" / "reports"

# Create reports folder
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

print("Project folder:", PROJECT_FOLDER)
print("Data folder:", RAW_FOLDER)

# Check whether data folder exists
if not RAW_FOLDER.exists():
    raise FileNotFoundError(
        f"Data folder not found: {RAW_FOLDER}"
    )

# Numeric columns
NUMERIC_COLUMNS = ["QTY", "RATE", "AMOUNT"]

# Store invalid records
invalid_records = []

# Store file errors
file_errors = []

# Find CSV files
csv_files = [
    file for file in RAW_FOLDER.iterdir()
    if file.is_file()
    and file.suffix.lower() == ".csv"
]

print("\nTotal CSV files found:", len(csv_files))

# Check every CSV file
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

        # Check each numeric column
        for column in NUMERIC_COLUMNS:

            if column not in df.columns:
                print(column, "column is missing")
                continue

            # Identify non-empty original values
            non_empty = (
                df[column].notna()
                & df[column].astype(str).str.strip().ne("")
            )

            # Convert values into numbers
            numeric_values = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            # Find text or invalid numeric values
            invalid_text = non_empty & numeric_values.isna()

            # Find zero or negative values
            invalid_number = (
                numeric_values.notna()
                & (numeric_values <= 0)
            )

            # Combine both conditions
            invalid_mask = invalid_text | invalid_number

            invalid_rows = df[invalid_mask]

            print(
                column,
                "invalid values:",
                len(invalid_rows)
            )

            # Store invalid records
            for index, row in invalid_rows.iterrows():

                if invalid_text.loc[index]:
                    reason = "Not a valid number"
                else:
                    reason = "Zero or negative value"

                invalid_records.append({
                    "SOURCE_FILE": file_path.name,
                    "CSV_ROW_NUMBER": index + 2,
                    "TXN_NO": row.get("TXN_NO", ""),
                    "COLUMN_NAME": column,
                    "INVALID_VALUE": row[column],
                    "REASON": reason
                })

    except Exception as error:

        print("Error:", error)

        file_errors.append({
            "SOURCE_FILE": file_path.name,
            "ERROR": str(error)
        })


# Create numeric validation report
report = pd.DataFrame(
    invalid_records,
    columns=[
        "SOURCE_FILE",
        "CSV_ROW_NUMBER",
        "TXN_NO",
        "COLUMN_NAME",
        "INVALID_VALUE",
        "REASON"
    ]
)

# Save report
output_file = REPORT_FOLDER / "numeric_validation_report.csv"

report.to_csv(output_file, index=False)

# Save error report
error_report = pd.DataFrame(
    file_errors,
    columns=["SOURCE_FILE", "ERROR"]
)

error_file = REPORT_FOLDER / "numeric_validation_errors.csv"

error_report.to_csv(error_file, index=False)

# Final summary
print("\n========== NUMERIC VALIDATION SUMMARY ==========")

print("Total CSV files:", len(csv_files))
print("Total invalid records:", len(report))
print("Files with reading errors:", len(file_errors))

print("\nInvalid values by column:")

if not report.empty:
    print(report["COLUMN_NAME"].value_counts().to_string())
else:
    print("No invalid numeric values found.")

print("\nNumeric report saved at:")
print(output_file)

print("\nError report saved at:")
print(error_file)

print("\nNumeric validation completed!")