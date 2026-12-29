from pathlib import Path
import sqlite3,json,os
import pandas as pd
os.chdir(Path(__file__).resolve().parent)
p=Path('Data/Processed')
d=pd.read_csv(p/'customer_risk_scores.csv')
a=pd.read_excel('Data/Raw/Telco_customer_churn.xlsx')
m=json.loads(Path('models/model_metrics.json').read_text())
assert len(d)==len(a)==d.customer_id.nunique()==7043
x=d.merge(a,left_on='customer_id',right_on='CustomerID',validate='1:1')
assert len(x)==len(d) and (x.churn_value==x['Churn Value']).all() and (x.monthly_charges==x['Monthly Charges']).all()
assert d.churn_value.sum()==1869 and d.churn_probability.between(0,1).all()
assert (d.risk_band.eq('High')==d.churn_probability.ge(.60)).all()
c=sqlite3.connect(':memory:')
d.to_sql('customer_risk_scores',c,index=False)
s=pd.read_sql(Path('sql/05_segments.sql').read_text(),c)
assert s.customers.sum()==7043 and s.churned.sum()==1869 and s.flagged.sum()==1013 and round(s.charges.sum(),2)==76138.95
s.to_csv('reports/segments.csv',index=False)
t=m['confusion_matrix'];assert sum(t.values())==m['test_rows']
for k,v in [('precision',342/747),('recall',342/374)]:
 assert abs(m['test_metrics_tuned_threshold'][k]-v)<1e-8
Path('Dashboard.html').write_text(Path('dashboard.template').read_text(encoding='utf8').replace('DATAHERE',s.to_json(orient='values')),encoding='utf8')
print(s.head(3).to_string(index=False))
