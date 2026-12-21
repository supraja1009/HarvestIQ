import pandas as pd
from pathlib import Path

# Automatically identify project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Input and output folders
RAW_FOLDER = PROJECT_FOLDER / "data"
REPORT_FOLDER = PROJECT_FOLDER / "data" / "reports"

# Create reports folder
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

# Required columns
REQUIRED_COLUMNS = [
    "TXN_NO",
    "TXN_DATE",
    "TYPE",
    "PARTY_CODE",
    "PARTY_NAME",
    "MOBILE",
    "VILLAGE",
    "VARIETY",
    "GRADE",
    "QTY",
    "UNIT",
    "RATE",
    "AMOUNT",
    "MARKET",
    "PAY_DATE",
    "REMARKS",
    "REJECT_PCT",
    "TRUCK_NO"
]

print("Project folder:", PROJECT_FOLDER)
print("Data folder:", RAW_FOLDER)

# Check whether folder exists
if not RAW_FOLDER.exists():
    raise FileNotFoundError(
        f"Data folder not found: {RAW_FOLDER}"
    )

# Find CSV files
csv_files = [
    file for file in RAW_FOLDER.iterdir()
    if file.is_file()
    and file.suffix.lower() == ".csv"
]

print("\nTotal CSV files found:", len(csv_files))

results = []

# Check every CSV file
for file_path in csv_files:

    print("\nChecking:", file_path.name)

    try:
        # Read CSV file
        df = pd.read_csv(file_path)

        # Clean column names
        actual_columns = [
            str(column).strip().upper()
            for column in df.columns
        ]

        # Find missing columns
        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in actual_columns
        ]

        # Find additional columns
        extra_columns = [
            column for column in actual_columns
            if column not in REQUIRED_COLUMNS
        ]

        # Validation status
        status = "PASS" if not missing_columns else "FAIL"

        print("Total rows:", len(df))
        print("Total columns:", len(df.columns))
        print("Missing columns:", missing_columns)
        print("Extra columns:", extra_columns)
        print("Status:", status)

        results.append({
            "FILE_NAME": file_path.name,
            "TOTAL_ROWS": len(df),
            "TOTAL_COLUMNS": len(df.columns),
            "MISSING_COLUMNS": ", ".join(missing_columns),
            "EXTRA_COLUMNS": ", ".join(extra_columns),
            "STATUS": status
        })

    except Exception as error:

        print("Error reading file:", error)

        results.append({
            "FILE_NAME": file_path.name,
            "TOTAL_ROWS": 0,
            "TOTAL_COLUMNS": 0,
            "MISSING_COLUMNS": "",
            "EXTRA_COLUMNS": "",
            "STATUS": "ERROR"
        })


# Create validation report
report = pd.DataFrame(
    results,
    columns=[
        "FILE_NAME",
        "TOTAL_ROWS",
        "TOTAL_COLUMNS",
        "MISSING_COLUMNS",
        "EXTRA_COLUMNS",
        "STATUS"
    ]
)

# Save CSV report
output_file = REPORT_FOLDER / "column_validation_report.csv"

report.to_csv(output_file, index=False)

# Final summary
print("\n========== FINAL REPORT ==========")

print(report.to_string(index=False))

print("\n========== VALIDATION SUMMARY ==========")

print("Total files:", len(report))
print("PASS:", (report["STATUS"] == "PASS").sum())
print("FAIL:", (report["STATUS"] == "FAIL").sum())
print("ERROR:", (report["STATUS"] == "ERROR").sum())

print("\nReport saved at:")
print(output_file)

print("\nColumn validation completed!")