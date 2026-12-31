from pathlib import Path
import duckdb

# Project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Database path
DATABASE_FILE = PROJECT_FOLDER / "data" / "harvestiq.duckdb"

# Connect to database
con = duckdb.connect(str(DATABASE_FILE))

# Check duplicate transaction numbers
query = """
SELECT
    TXN_NO,
    COUNT(*) AS record_count
FROM clean_transactions
WHERE TXN_NO IS NOT NULL
GROUP BY TXN_NO
HAVING COUNT(*) > 1
ORDER BY record_count DESC
LIMIT 20;
"""

print("\nDUPLICATE TRANSACTION REPORT")

result = con.execute(query).fetchall()

if result:
    for row in result:
        print(row)
else:
    print("No duplicate transaction numbers found.")
query = """
SELECT
    COUNT(*) AS exact_duplicate_groups
FROM (
    SELECT
        TXN_NO,
        TXN_DATE,
        TYPE,
        PARTY_CODE,
        PARTY_NAME,
        VARIETY,
        GRADE,
        QTY,
        UNIT,
        RATE,
        AMOUNT,
        MARKET,
        PAY_DATE
    FROM clean_transactions
    GROUP BY ALL
    HAVING COUNT(*) > 1
);
"""

result = con.execute(query).fetchone()

print("Exact duplicate groups:", result[0])    

con.close()
print("\nDuplicate check completed!")
