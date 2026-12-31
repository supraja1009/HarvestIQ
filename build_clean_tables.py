from pathlib import Path
import duckdb

# Step 1: Get project directory
from pathlib import Path
import duckdb

# Step 1: Project folder location
PIPELINE_FOLDER = Path(__file__).resolve().parent
SQL_FOLDER = PIPELINE_FOLDER.parent

PROJECT_FOLDER = SQL_FOLDER.parent

# Step 2: Database location
DATABASE_FILE = PROJECT_FOLDER / "data" / "harvestiq.duckdb"

# Ensure database folder exists
DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

# Step 3: Connect to DuckDB
connection = duckdb.connect(str(DATABASE_FILE))

# Step 4: SQL files in execution order
sql_files = [
    "01_clean_transactions.sql",
    "02_transaction_measures.sql"
]

try:

    for filename in sql_files:

        sql_file = SQL_FOLDER / filename

        if not sql_file.exists():
            raise FileNotFoundError(
                f"SQL file not found: {sql_file}"
            )

        print(f"\nRunning {filename}")

        sql_query = sql_file.read_text(
            encoding="utf-8"
        )

        connection.execute(sql_query)

        print(f"{filename} completed successfully!")

    # Step 5: Check clean transactions
    clean_count = connection.execute("""
        SELECT COUNT(*)
        FROM clean_transactions
    """).fetchone()[0]

    # Step 6: Check transaction measures
    measure_count = connection.execute("""
        SELECT COUNT(*)
        FROM transaction_measures
    """).fetchone()[0]

    print("\n========== BUILD SUMMARY ==========")

    print("Clean transactions:", clean_count)
    print("Transaction measures:", measure_count)

    print("\nAll SQL files executed successfully!")

except Exception as error:

    print("\nBUILD FAILED!")
    print("Error:", error)

    raise

finally:

    connection.close()