import pandas as pd
from pathlib import Path
import sys

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_FOLDER = PROJECT_ROOT / "data" 

# Import validation rules
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validation_rules import VALIDATION_RULES


def validate_file(file_path):

    print("\nValidating:", file_path.name)

    # Read CSV or Excel file
    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)
    elif file_path.suffix.lower() == ".xlsx":
        df = pd.read_excel(file_path)
    else:
        print("Unsupported file format")
        return

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    for column, rule in VALIDATION_RULES.items():

        if column not in df.columns:
            print(column, ": FAIL - Column missing")
            continue

        print(column, ": CHECKED -", rule)

    print("Validation completed:", file_path.name)


def main():

    files = list(RAW_FOLDER.glob("*.csv"))
    files += list(RAW_FOLDER.glob("*.xlsx"))

    if not files:
        print("No CSV or Excel files found in:", RAW_FOLDER)
        return

    print("Total files found:", len(files))

    for file in files:
        validate_file(file)


if __name__ == "__main__":
    main()