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

# Date columns to validate
DATE_COLUMNS = ["TXN_DATE", "PAY_DATE"]

# Store invalid date records
invalid_records = []

# Store file errors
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

        # Check each date column
        for column in DATE_COLUMNS:

            if column not in df.columns:
                print(column, "column is missing")
                continue

            # Identify non-empty values
            non_empty = (
                df[column].notna()
                & df[column].astype(str).str.strip().ne("")
            )

            # Convert values into dates
            converted_dates = pd.to_datetime(
                df[column],
                errors="coerce",
                dayfirst=True
            )

            # Find invalid non-empty dates
            invalid_mask = non_empty & converted_dates.isna()

            invalid_rows = df[invalid_mask].copy()

            print(
                column,
                "invalid dates:",
                len(invalid_rows)
            )

            # Add invalid records to report
            for index, row in invalid_rows.iterrows():

                invalid_records.append({
                    "SOURCE_FILE": file_path.name,
                    "CSV_ROW_NUMBER": index + 2,
                    "COLUMN_NAME": column,
                    "INVALID_VALUE": str(row[column]),
                    "REASON": "Invalid date format or value"
                })

    except Exception as error:

        print("Error:", error)

        file_errors.append({
            "SOURCE_FILE": file_path.name,
            "ERROR": str(error)
        })


# Create final invalid date report
report = pd.DataFrame(
    invalid_records,
    columns=[
        "SOURCE_FILE",
        "CSV_ROW_NUMBER",
        "COLUMN_NAME",
        "INVALID_VALUE",
        "REASON"
    ]
)

# Save invalid date report
output_file = REPORT_FOLDER / "invalid_dates_report.csv"

report.to_csv(output_file, index=False)

# Save file error report
error_report = pd.DataFrame(
    file_errors,
    columns=["SOURCE_FILE", "ERROR"]
)

error_file = REPORT_FOLDER / "date_validation_errors.csv"

error_report.to_csv(error_file, index=False)

# Final summary
print("\n========== DATE VALIDATION SUMMARY ==========")

print("Total CSV files:", len(csv_files))
print("Total invalid date records:", len(report))
print("Files with reading errors:", len(file_errors))

print("\nInvalid dates by column:")

if not report.empty:
    print(report["COLUMN_NAME"].value_counts().to_string())
else:
    print("No invalid dates found.")

print("\nInvalid date report saved at:")
print(output_file)

print("\nError report saved at:")
print(error_file)

print("\nDate validation completed!")