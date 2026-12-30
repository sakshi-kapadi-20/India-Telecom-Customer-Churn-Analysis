SELECT * FROM telecom_customers;
SELECT COUNT(*) FROM telecom_customers;
SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) FILTER (WHERE churn = 'No') AS retained_customers
FROM telecom_customers;

SELECT
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM telecom_customers;


SELECT
    telecom_provider,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY telecom_provider
ORDER BY churn_rate DESC;


SELECT
    plan_type,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY plan_type
ORDER BY churn_rate DESC;


SELECT
    city,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY city
ORDER BY churn_rate DESC;




SELECT
    gender,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY gender
ORDER BY churn_rate DESC;


SELECT
    CASE
        WHEN tenure_months <= 12 THEN '0-12 Months'
        WHEN tenure_months <= 24 THEN '13-24 Months'
        WHEN tenure_months <= 36 THEN '25-36 Months'
        ELSE 'Above 36 Months'
    END AS tenure_group,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY tenure_group
ORDER BY churn_rate DESC;



SELECT
    payment_method,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) AS total_customers,
    ROUND(
        COUNT(*) FILTER (WHERE churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate
FROM telecom_customers
GROUP BY payment_method
ORDER BY churn_rate DESC;


SELECT
    churn_reason,
    COUNT(*) AS customer_count
FROM telecom_customers
WHERE churn = 'Yes'
GROUP BY churn_reason
ORDER BY customer_count DESC;



SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(*) - COUNT(DISTINCT customer_id) AS duplicate_customer_ids
FROM telecom_customers;