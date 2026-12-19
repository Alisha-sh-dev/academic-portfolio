
-- ============================================================
-- CREDIT CARD FRAUD ANALYTICS
-- DATA QUALITY CHECKS
-- Engine: Trino SQL
-- ============================================================

-- 1. Inspect the available table structure
SHOW TABLES;

-- Replace with your actual catalog, schema and table.
DESCRIBE your_catalog.your_schema.clean_transactions;

-- 2. Inspect the dataset
SELECT *
FROM your_catalog.your_schema.clean_transactions
LIMIT 20;

-- 3. Count total transaction records
SELECT COUNT(*) AS total_records
FROM your_catalog.your_schema.clean_transactions;

-- 4. Check duplicate transaction records
-- Replace transaction_id with the actual unique identifier.
SELECT
    transaction_id,
    COUNT(*) AS duplicate_count
FROM your_catalog.your_schema.clean_transactions
GROUP BY transaction_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

-- 5. Check missing transaction identifiers
SELECT COUNT(*) AS missing_transaction_ids
FROM your_catalog.your_schema.clean_transactions
WHERE transaction_id IS NULL;

-- 6. Check missing values
-- Add actual dataset columns after inspecting DESCRIBE.
SELECT
    COUNT(*) AS total_records,
    COUNT(transaction_id) AS non_null_transaction_ids
FROM your_catalog.your_schema.clean_transactions;

-- 7. Inspect transaction amount distribution
-- Replace amount with the actual transaction-value column.
SELECT
    MIN(amount) AS minimum_amount,
    MAX(amount) AS maximum_amount,
    AVG(amount) AS average_amount,
    COUNT(*) AS transaction_count
FROM your_catalog.your_schema.clean_transactions;

-- 8. Identify invalid transaction amounts
SELECT *
FROM your_catalog.your_schema.clean_transactions
WHERE amount IS NULL
   OR amount < 0;

-- 9. Check distinct transaction categories
SELECT
    category,
    COUNT(*) AS transaction_count
FROM your_catalog.your_schema.clean_transactions
GROUP BY category
ORDER BY transaction_count DESC;

-- 10. Check distinct transaction channels
SELECT
    channel,
    COUNT(*) AS transaction_count
FROM your_catalog.your_schema.clean_transactions
GROUP BY channel
ORDER BY transaction_count DESC;
