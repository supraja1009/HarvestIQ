-- File: 02_transaction_measures.sql
-- Purpose: Build transaction-level business measures.
-- Output: transaction_measures
-- Measure: Payment delay in days.

CREATE OR REPLACE TABLE transaction_measures AS

SELECT

    *,

    DATE_DIFF(
        'day',
        TXN_DATE,
        PAY_DATE
    ) AS PAYMENT_DELAY_DAYS

FROM clean_transactions;