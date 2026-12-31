import duckdb

con = duckdb.connect("data/harvestiq.duckdb")

result = con.execute("""
    SELECT
        TXN_NO,
        TXN_DATE,
        PAY_DATE,
        PAYMENT_DELAY_DAYS
    FROM transaction_measures
    LIMIT 10
""").fetchdf()

print(result)

con.close()