
-- ============================================================
-- CREDIT CARD FRAUD ANALYTICS
-- ADVANCED ANALYTICS
-- Engine: Trino SQL
-- ============================================================

-- 1. Top three transaction categories by transaction value
WITH category_summary AS (
    SELECT
        category,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_value
    FROM your_catalog.your_schema.clean_transactions
    GROUP BY category
),
ranked_categories AS (
    SELECT
        *,
        DENSE_RANK() OVER (
            ORDER BY total_value DESC
        ) AS category_rank
    FROM category_summary
)
SELECT *
FROM ranked_categories
WHERE category_rank <= 3
ORDER BY category_rank;

-- 2. Device and IP risk analysis
-- Replace device_id and ip_address with actual column names.
SELECT
    device_id,
    ip_address,
    COUNT(*) AS transaction_count,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_count,
    ROUND(
        100.0 * SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS fraud_percentage
FROM your_catalog.your_schema.clean_transactions
GROUP BY device_id, ip_address
HAVING COUNT(*) >= 2
ORDER BY fraud_percentage DESC, transaction_count DESC;

-- 3. Cross-border transaction analysis
-- Replace country and cardholder_country with actual fields.
SELECT
    country,
    cardholder_country,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_transaction_value,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_count
FROM your_catalog.your_schema.clean_transactions
GROUP BY country, cardholder_country
ORDER BY fraud_count DESC;

-- 4. High-value transactions associated with fraud
SELECT
    category,
    COUNT(*) AS transaction_count,
    AVG(amount) AS average_amount,
    MAX(amount) AS maximum_amount,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_count
FROM your_catalog.your_schema.clean_transactions
GROUP BY category
ORDER BY maximum_amount DESC;

-- 5. Fraud rate by transaction channel and category
SELECT
    channel,
    category,
    COUNT(*) AS transaction_count,
    SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        AS fraud_count,
    ROUND(
        100.0 * SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS fraud_rate_percentage
FROM your_catalog.your_schema.clean_transactions
GROUP BY channel, category
ORDER BY fraud_rate_percentage DESC;

-- 6. Rank transaction channels by fraud rate
WITH channel_metrics AS (
    SELECT
        channel,
        COUNT(*) AS transaction_count,
        SUM(CASE WHEN is_fraud = TRUE THEN 1 ELSE 0 END)
            AS fraud_count
    FROM your_catalog.your_schema.clean_transactions
    GROUP BY channel
)
SELECT
    channel,
    transaction_count,
    fraud_count,
    ROUND(
        100.0 * fraud_count / NULLIF(transaction_count, 0),
        2
    ) AS fraud_rate_percentage,
    RANK() OVER (
        ORDER BY
            1.0 * fraud_count / NULLIF(transaction_count, 0) DESC
    ) AS fraud_rate_rank
FROM channel_metrics
ORDER BY fraud_rate_rank;
