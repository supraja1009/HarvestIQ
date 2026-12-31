
from pathlib import Path
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parents[2]

matches = list(PROJECT_FOLDER.rglob(
    "Market_Wise_Price_Arrival_30-12-2026_10-54-39_AM.csv"
))

if matches:
    df = pd.read_csv(matches[0], header=2)

    print("CORRECT COLUMN HEADINGS:")
    for col in df.columns:
        print(col)

    print("\nTotal columns:", len(df.columns))
else:
    print("CSV file not found")