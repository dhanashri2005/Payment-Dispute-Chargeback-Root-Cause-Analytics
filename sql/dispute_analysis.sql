-- Monthly dispute and chargeback trend
SELECT strftime('%Y-%m', dispute_date) AS month, COUNT(*) AS dispute_cases,
 SUM(chargeback_flag) AS chargeback_cases, ROUND(SUM(transaction_amount),2) AS disputed_amount,
 ROUND(AVG(handling_time_minutes),1) AS avg_handling_minutes
FROM disputes GROUP BY month ORDER BY month;

-- Root-cause mix and operational impact
SELECT dispute_reason, COUNT(*) AS case_count,
 ROUND(AVG(chargeback_flag)*100,2) AS chargeback_share_pct,
 ROUND(SUM(transaction_amount),2) AS disputed_amount,
 ROUND(AVG(handling_time_minutes),1) AS avg_handling_minutes
FROM disputes GROUP BY dispute_reason ORDER BY case_count DESC;

-- Merchant category chargeback ratio proxy
SELECT merchant_category, COUNT(*) AS dispute_cases, SUM(chargeback_flag) AS chargeback_cases,
 ROUND(100.0*SUM(chargeback_flag)/COUNT(*),2) AS chargeback_ratio_proxy_pct,
 ROUND(SUM(transaction_amount),2) AS disputed_amount,
 SUM(repeat_dispute_flag) AS repeat_dispute_cases
FROM disputes GROUP BY merchant_category ORDER BY chargeback_ratio_proxy_pct DESC;

-- Repeat billing and unauthorized-use driver segmentation
SELECT CASE WHEN unauthorized_flag=1 THEN 'UNAUTHORIZED'
 WHEN dispute_reason='RECURRING_BILLING' THEN 'REPEAT_BILLING' ELSE 'OTHER' END AS driver_group,
 COUNT(*) AS case_count, SUM(chargeback_flag) AS chargeback_cases,
 ROUND(AVG(handling_time_minutes),1) AS avg_handling_minutes
FROM disputes GROUP BY driver_group ORDER BY case_count DESC;

-- Outcomes
SELECT case_outcome, COUNT(*) AS case_count,
 ROUND(AVG(transaction_amount),2) AS avg_disputed_amount,
 ROUND(AVG(handling_time_minutes),1) AS avg_handling_minutes
FROM disputes GROUP BY case_outcome ORDER BY case_count DESC;
