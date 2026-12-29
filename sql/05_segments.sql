WITH segments AS (
 SELECT contract,tenure_group,internet_service,payment_method,
 count(*) customers,sum(churn_value) churned,
 sum(case when churn_value=0 and risk_band='High' then 1 else 0 end) flagged,
 round(sum(case when churn_value=0 and risk_band='High' then monthly_charges else 0 end),2) charges
 FROM customer_risk_scores GROUP BY 1,2,3,4
)
SELECT *,round(100.0*churned/customers,2) churn_pct,
dense_rank() over(order by charges desc) exposure_rank
FROM segments ORDER BY exposure_rank,customers DESC;
