
-- ============================================================
-- CREDIT CARD FRAUD ANALYTICS
-- EXPLORATORY DATA ANALYSIS
-- Engine: Trino SQL
-- ============================================================

-- 1. Overall transaction statistics
SELECT
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_transaction_value,
    AVG(amount) AS average_transaction_value,
    MIN(amount) AS minimum_transaction_value,
    MAX(amount) AS maximum_transaction_value
FROM your_catalog.your_schema.clean_transactions;

-- 2. Transaction distribution by category
SELECT
    category,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_value,
    AVG(amount) AS average_value
FROM your_catalog.your_schema.clean_transactions
GROUP BY category
ORDER BY transaction_count DESC;

-- 3. Transaction distribution by channel
SELECT
    channel,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_value,
    AVG(amount) AS average_value
FROM your_catalog.your_schema.clean_transactions
GROUP BY channel
ORDER BY transaction_count DESC;

-- 4. Fraud distribution by category
SELECT
    category,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_transactions
FROM your_catalog.your_schema.clean_transactions
GROUP BY category
ORDER BY fraud_transactions DESC;

-- 5. Fraud distribution by transaction channel
SELECT
    channel,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_transactions,
    ROUND(
        100.0 * SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS fraud_percentage
FROM your_catalog.your_schema.clean_transactions
GROUP BY channel
ORDER BY fraud_percentage DESC;

-- 6. High-value transaction analysis
SELECT *
FROM your_catalog.your_schema.clean_transactions
ORDER BY amount DESC
LIMIT 20;

-- 7. Daily transaction trends
-- Replace transaction_timestamp with the actual timestamp column.
SELECT
    CAST(transaction_timestamp AS DATE) AS transaction_date,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_transaction_value
FROM your_catalog.your_schema.clean_transactions
GROUP BY CAST(transaction_timestamp AS DATE)
ORDER BY transaction_date;

-- 8. Transaction value by fraud classification
SELECT
    is_fraud,
    COUNT(*) AS transaction_count,
    AVG(amount) AS average_amount,
    SUM(amount) AS total_amount
FROM your_catalog.your_schema.clean_transactions
GROUP BY is_fraud
ORDER BY is_fraud;
