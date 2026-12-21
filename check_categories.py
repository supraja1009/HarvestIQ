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

# Check data folder
if not RAW_FOLDER.exists():
    raise FileNotFoundError(
        f"Data folder not found: {RAW_FOLDER}"
    )

# Columns to check
CATEGORY_COLUMNS = [
    "TYPE",
    "UNIT",
    "GRADE",
    "VARIETY"
]

# Store category values
all_results = []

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

        # Check category columns
        for column in CATEGORY_COLUMNS:

            if column not in df.columns:
                print(column, "column is missing")
                continue

            # Count unique values
            value_counts = df[column].value_counts(
                dropna=False
            )

            print("\nColumn:", column)
            print(value_counts)

            # Store results
            for value, count in value_counts.items():

                if pd.isna(value):
                    displayed_value = ""
                    status = "MISSING"

                else:
                    displayed_value = str(value).strip()

                    if displayed_value == "":
                        status = "MISSING"
                    else:
                        status = "REVIEW"

                all_results.append({

                    "SOURCE_FILE": file_path.name,
                    "COLUMN_NAME": column,
                    "VALUE": displayed_value,
                    "COUNT": count,
                    "STATUS": status

                })

    except Exception as error:

        print("Error reading file:", error)

        file_errors.append({
            "SOURCE_FILE": file_path.name,
            "ERROR": str(error)
        })


# Create category report
report = pd.DataFrame(
    all_results,
    columns=[
        "SOURCE_FILE",
        "COLUMN_NAME",
        "VALUE",
        "COUNT",
        "STATUS"
    ]
)

# Save category report
output_file = REPORT_FOLDER / "category_validation_report.csv"

report.to_csv(output_file, index=False)

# Save error report
error_report = pd.DataFrame(
    file_errors,
    columns=["SOURCE_FILE", "ERROR"]
)

error_file = REPORT_FOLDER / "category_validation_errors.csv"

error_report.to_csv(error_file, index=False)


# Final summary
print("\n========== CATEGORY VALIDATION SUMMARY ==========")

print("Total CSV files:", len(csv_files))
print("Total category records:", len(report))

print(
    "Missing category records:",
    (report["STATUS"] == "MISSING").sum()
)

print(
    "Records requiring review:",
    (report["STATUS"] == "REVIEW").sum()
)

print("Files with reading errors:", len(file_errors))

print("\nCategory report saved at:")
print(output_file)

print("\nError report saved at:")
print(error_file)

print("\nCategory validation completed!")