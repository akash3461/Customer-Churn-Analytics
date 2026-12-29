# Telecom customer churn | Power BI

Open Customer-Churn.pbix in Power BI Desktop. The file contains a fixed snapshot with 7,043 rows, 16 DAX measures and three pages. Refresh reloads the embedded snapshot. Customer identifiers, cities and coordinates are excluded. Check source data redistribution rights before publishing.

1. **Churn overview** compares customer counts and churn rates by contract, tenure, internet service and payment method.
2. **Revenue exposure** compares monthly charges across active and churned accounts. Churned charges are a proxy based on customer bills. Annualised Revenue Lost multiplies that figure by 12 and is a scenario only.
3. **Retention priorities** highlights active accounts scoring at least 0.60 in the supplied five-fold out-of-fold predictions. The risk score is a ranking signal. Flagged charges are monthly bills, not expected losses.

Each page has four independent dropdown slicers. Select a contract and compare the changes in customer mix. Clear filters to restore totals.

## Findings
- 1,869 of 7,043 customers churned (26.5%). The rate was 42.7% for monthly contracts versus 2.8% for two-year contracts.
- Monthly charges for churned accounts totaled $139,130.85.
- 1,013 active accounts were high risk, with combined monthly charges of $76,138.95.

Test onboarding support for newer monthly fiber customers. Measure churn and margin against a randomized comparison group before expanding outreach.
