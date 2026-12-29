# Telecom customer churn and retention
**Akash Malhari Chavan** | Power BI, DAX, Power Query, Python, pandas, SQLite, scikit-learn

**[Open the Power BI report](powerbi/Customer-Churn.pbix)** in Power BI Desktop. See the [Power BI guide](powerbi/README.md) and [16 DAX measures](powerbi/Churn-Measures.dax).

Open **Dashboard.html** in a browser. It works offline and contains grouped data only. Filter by contract, tenure, internet service and payment method. The bottom table ranks the five largest active high-risk segments by combined monthly charges. Full rankings are in reports/segments.csv.

## Decision
Start with a small onboarding and billing support pilot for month-to-month fiber customers paying by electronic check in their first 12 months. Of 631 such customers, 449 churned (71.2%), compared with 1,869 of 7,043 overall (26.5%). Of the 182 still active in that segment, 173 scored at least 0.60 and accounted for $13,975.20 in monthly charges.

Before outreach, rescore current accounts using only information available at contact time. Randomly assign eligible accounts to outreach or usual service. Compare 90-day churn and retained margin after contact and offer costs. This snapshot cannot establish causes, future savings or a time-based churn forecast.

## How to reproduce
Use Python 3.11 and run these commands from the extracted folder.

    python -m pip install -r requirements.txt
    python verify.py

The second command needs only pandas and openpyxl plus standard Python libraries. It checks the original workbook against the scored CSV, validates saved metrics and executes sql/05_segments.sql in SQLite before rebuilding the rankings and dashboard. For full retraining, launch Jupyter and run notebooks 01 through 07 in order from the notebooks directory. Notebook 05 creates the model for 06. Notebook 07 runs SQL scripts 01 through 04. Run verify.py again after scoring. Checks target the supplied snapshot and may flag changes after retraining.

## Evaluation
Notebook 05 selected logistic regression. At the 0.33 screening threshold on 1,409 held-out records, it flagged 342 of 374 churners and 405 non-churners. Recall was 91.4%, precision 45.8%, and reported ROC-AUC 0.851. A broad screen may suit low-cost outreach. At 0.50, recall was 80.2% and precision 51.4%.

Notebook 06 separately generated five-fold out-of-fold scores across all records. The dashboard uses the higher 0.60 cutoff for prioritization. Across all segments 1,013 active accounts met it, totaling $76,138.95 in monthly charges. Scores are rankings, not calibrated forecasts. Validate on later cohorts before deployment.

## Files
- reports/Churn_Analysis_Report.md and images/ contain the original analysis. Interpret revenue figures as monthly charges associated with accounts, not realized losses.
- powerbi/ contains the native report with embedded data. The separate import.pq is an optional CSV loader. Rebuilding the HTML dashboard does not update the PBIX.
- Data/Raw contains the supplied Telco workbook. Confirm dataset redistribution rights before making the repository public.
