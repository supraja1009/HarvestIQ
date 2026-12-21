import pandas as pd
from pathlib import Path

# Step 1: Project folders
PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FOLDER = PROJECT_ROOT / "data"

REPORT_FOLDER = RAW_FOLDER / "reports"

# Step 2: Create reports folder
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)


# Step 3: Function to check duplicate rows
def check_duplicates(file_path):

    print("\n===================================")
    print("Checking:", file_path.name)
    print("===================================")

    # Read CSV file
    df = pd.read_csv(file_path)

    # Find exact duplicate rows
    duplicate_rows = df[df.duplicated(keep="first")]

    # Count rows
    total_rows = len(df)
    duplicate_count = len(duplicate_rows)

    print("Total rows:", total_rows)
    print("Duplicate rows:", duplicate_count)

    # Save duplicate records separately
    if duplicate_count > 0:

        output_file = REPORT_FOLDER / (
            file_path.stem + "_duplicates.csv"
        )

        duplicate_rows.to_csv(output_file, index=False)

        print("Duplicate records saved:", output_file.name)

    else:
        print("No duplicate records found.")

    print("Duplicate checking completed:", file_path.name)


# Step 4: Main function
def main():

    files = list(RAW_FOLDER.glob("*.csv"))

    if not files:
        print("No CSV files found in:", RAW_FOLDER)
        return

    print("Total CSV files found:", len(files))

    for file in files:
        check_duplicates(file)

    print("\n===================================")
    print("ALL DUPLICATE CHECKING COMPLETED")
    print("===================================")


# Step 5: Run program
if __name__ == "__main__":
    main()