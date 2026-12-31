from pathlib import Path
import pandas as pd
import duckdb

# 1. Find project folder automatically
CURRENT_FILE = Path(__file__).resolve()

PROJECT_FOLDER = next(
    (
        p for p in CURRENT_FILE.parents
        if (p / "data").is_dir()
    ),
    None
)

if PROJECT_FOLDER is None:
    raise FileNotFoundError("Project data folder not found.")

DATA_FOLDER = PROJECT_FOLDER / "data"
DATABASE_FILE = DATA_FOLDER / "harvestiq.duckdb"

print("PROJECT FOLDER:", PROJECT_FOLDER)
print("DATA FOLDER:", DATA_FOLDER)

# 2. Find CSV files
csv_files = sorted(
    file for file in DATA_FOLDER.iterdir()
    if file.is_file()
    and file.suffix.lower() == ".csv"
)

print("\nCSV FILES FOUND:", len(csv_files))

for file in csv_files:
    print("Found:", file.name)

if len(csv_files) != 11:
    raise ValueError(
        f"Expected 11 CSV files, found {len(csv_files)}"
    )

# 3. Read CSV files
all_data = []
expected_columns = None

for file_path in csv_files:

    print("\nReading:", file_path.name)

    df = pd.read_csv(
        file_path,
        dtype="string",
        encoding="utf-8-sig"
    )

    df.columns = [
        str(col).strip().upper()
        for col in df.columns
    ]

    if df.columns.duplicated().any():
        raise ValueError(
            f"Duplicate columns in {file_path.name}"
        )

    if expected_columns is None:
        expected_columns = list(df.columns)

    elif set(df.columns) != set(expected_columns):
        raise ValueError(
            f"Column mismatch in {file_path.name}"
        )

    df = df[expected_columns].copy()

    df["SOURCE_FILE"] = file_path.name
    df["SOURCE_ROW"] = range(2, len(df) + 2)

    all_data.append(df)

    print("Rows loaded:", len(df))

# 4. Combine all CSV files
combined_df = pd.concat(
    all_data,
    ignore_index=True
)

print("\nTOTAL RECORDS:", len(combined_df))

# 5. Create database
con = duckdb.connect(str(DATABASE_FILE))

try:

    con.register("excel_data", combined_df)

    con.execute("""
        CREATE OR REPLACE TABLE raw_transactions AS
        SELECT *
        FROM excel_data
    """)

    count = con.execute("""
        SELECT COUNT(*)
        FROM raw_transactions
    """).fetchone()[0]

    print("\nRAW TABLE CREATED SUCCESSFULLY!")
    print("CSV files:", len(csv_files))
    print("Total records:", count)

    print("\nSAMPLE RECORDS")

    print(
        con.execute("""
            SELECT *
            FROM raw_transactions
            LIMIT 5
        """).fetchdf()
    )

finally:
    con.close()

print("\nRAW DATA LOADING COMPLETED!")