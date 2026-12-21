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

# Store missing-value reports
all_missing = []

# Find CSV files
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

        # Find rows containing missing values
        missing_mask = df.isna().any(axis=1)

        missing_rows = df[missing_mask].copy()

        # Add source file name
        missing_rows["SOURCE_FILE"] = file_path.name

        # Add CSV row number (header is row 1)
        missing_rows["CSV_ROW_NUMBER"] = (
            missing_rows.index + 2
        )

        # Count missing values in each column
        missing_counts = df.isna().sum()

        # Total missing values
        total_missing = int(missing_counts.sum())

        # Rows with missing values
        total_missing_rows = len(missing_rows)

        print("Total rows:", len(df))
        print("Total columns:", len(df.columns))
        print("Rows with missing values:", total_missing_rows)
        print("Total missing values:", total_missing)

        print("\nMissing values by column:")

        print(
            missing_counts[missing_counts > 0]
            .to_string()
        )

        if total_missing_rows > 0:
            all_missing.append(missing_rows)

    except Exception as error:

        print("Error reading file:", error)


# Combine all missing-value reports
output_file = REPORT_FOLDER / "missing_values_report.csv"

if all_missing:

    final_report = pd.concat(
        all_missing,
        ignore_index=True
    )

    final_report.to_csv(
        output_file,
        index=False
    )

    print("\nMissing-value report saved:", output_file)

else:

    # Create an empty report with useful headers
    empty_report = pd.DataFrame(
        columns=[
            "SOURCE_FILE",
            "CSV_ROW_NUMBER"
        ]
    )

    empty_report.to_csv(
        output_file,
        index=False
    )

    print("\nNo missing values found in the CSV files.")

    print("Empty report saved:", output_file)


print("\n========== FINAL SUMMARY ==========")

print("Total CSV files:", len(csv_files))
print("Files with missing values:", len(all_missing))

print("\nReport saved at:")
print(output_file)

print("\nMissing-value checking completed!")