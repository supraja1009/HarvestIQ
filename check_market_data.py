from pathlib import Path
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parent.parent

CSV_FILE = PROJECT_FOLDER / "data" / "market_raw" / "kolar_tomato_prices.csv"

# Check whether the file exists
if not CSV_FILE.exists():
    print("ERROR: Market price CSV file not found!")
else:
    df = pd.read_csv(CSV_FILE)

    print("\nMARKET DATA COLUMNS:")
    print(df.columns.tolist())

    print("\nFIRST 5 ROWS:")
    print(df.head())

    print("\nTOTAL RECORDS:")
    print(len(df))