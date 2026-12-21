import pandas as pd
from pathlib import Path

# Folder containing CSV files
RAW_FOLDER = Path("data")

# Folder to save reports
REPORT_FOLDER = Path("data/reports")
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

TEST_WORDS = [
    "test",
    "testing",
    "demo",
    "sample",
    "dummy"
]


def find_test_rows(file_path):

    print("\nChecking:", file_path.name)

    df = pd.read_csv(file_path)

    # Search text columns
    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    mask = pd.Series(False, index=df.index)

    for column in text_columns:
        mask |= df[column].astype(str).str.contains(
            "|".join(TEST_WORDS),
            case=False,
            na=False,
            regex=True
        )

    test_rows = df[mask]

    print("Total rows:", len(df))
    print("Possible test rows:", len(test_rows))

    if not test_rows.empty:

        output_file = REPORT_FOLDER / (
            file_path.stem + "_test_rows.csv"
        )

        test_rows.to_csv(output_file, index=False)

        print("Test rows saved:", output_file.name)

    else:
        print("No possible test rows found.")


def main():

    files = list(RAW_FOLDER.glob("KFA_trades_*.csv"))

    print("Total CSV files found:", len(files))

    for file in files:
        find_test_rows(file)

    print("\nTest row checking completed!")


if __name__ == "__main__":
    main()