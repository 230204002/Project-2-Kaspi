"""Clean synthetic raw data and test two pre-specified hypotheses."""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats
P=Path(__file__).resolve().parent
raw=pd.read_csv(P/'data_raw.csv')
d=raw.drop_duplicates().copy()
d['month']=pd.to_datetime(d['month'],errors='raise')
for c in ['city','category','order_size','delivery_type']:
    d[c]=d[c].str.strip().str.title()
# Restore a missing city only when the same seller has one unambiguous city.
for i in d.index[d.city.isna()]:
    known=d.loc[d.seller_id.eq(d.at[i,'seller_id']),'city'].dropna().unique()
    if len(known)!=1: raise ValueError('Ambiguous city')
    d.at[i,'city']=known[0]
# Derive outcomes from source columns; no imputation of measured input costs.
d['profit_per_order_kzt']=(d.avg_order_value_kzt-d.non_delivery_cost_kzt-d.delivery_cost_kzt).round(2)
d['profit_margin_pct']=(100*d.profit_per_order_kzt/d.avg_order_value_kzt).round(4)
assert d[['seller_id','month']].duplicated().sum()==0
assert d.isna().sum().sum()==0
assert (d[['orders','avg_order_value_kzt','non_delivery_cost_kzt','delivery_cost_kzt']]>0).all().all()
assert d.year.eq(d.month.dt.year).all()
assert len(d)==1440
assert d.weight_kg.between(.2,4.9).all()
assert d.delivery_type.isin(['City','National','Express']).all()
# Check official fee consistency without regenerating the raw file.
v=d[d.year.eq(2026)]
x=v.avg_order_value_kzt
expected=np.select([x<1000,x<3000,x<5000,x<10000],[49.14,149.14,199.14,np.where(v.delivery_type.eq('City'),699.14,799.14)],default=v.delivery_type.map({'City':1099.14,'National':1299.14,'Express':1699.14}))
assert np.allclose(v.delivery_cost_kzt,expected)
# IQR flag is diagnostic, not a deletion rule; valid extreme costs are retained.
for c in ['avg_order_value_kzt','delivery_cost_kzt','profit_per_order_kzt']:
    q1,q3=d[c].quantile([.25,.75]); iqr=q3-q1
    print(c,'IQR flags:',int(((d[c]<q1-1.5*iqr)|(d[c]>q3+1.5*iqr)).sum()))
d=d.sort_values(['seller_id','month']); d.to_csv(P/'data_clean.csv',index=False,date_format='%Y-%m-%d')
# Each seller contributes one mean for each year, reducing repeated-month dependence.
p=d.groupby(['seller_id','order_size','year'])[['profit_per_order_kzt','profit_margin_pct']].mean().unstack('year')
a=p['profit_per_order_kzt'][2025]; b=p['profit_per_order_kzt'][2026]
loss=p['profit_margin_pct'][2025]-p['profit_margin_pct'][2026]
small=loss[loss.index.get_level_values('order_size')=='Small']; large=loss[loss.index.get_level_values('order_size')=='Large']
t1=stats.ttest_rel(a,b);t2=stats.ttest_ind(small,large,equal_var=False)
print(f'Raw {len(raw)}; clean {len(d)}; sellers {len(p)}')
print(f'H1 test: 2025={a.mean():.2f}; 2026={b.mean():.2f}; loss={(a-b).mean():.2f}; t={t1.statistic:.4f}; p={t1.pvalue:.6g}')
print(f'H2 test: small={small.mean():.4f}; large={large.mean():.4f}; difference={small.mean()-large.mean():.4f}; t={t2.statistic:.4f}; p={t2.pvalue:.6g}')
results=pd.DataFrame([dict(test='Paired t-test',n1=len(a),n2=len(b),mean1=a.mean(),mean2=b.mean(),difference=(a-b).mean(),unit='KZT per order',t=t1.statistic,p=t1.pvalue,decision='Reject H0' if t1.pvalue<.05 else 'Do not reject H0'),dict(test='Welch t-test',n1=len(small),n2=len(large),mean1=small.mean(),mean2=large.mean(),difference=small.mean()-large.mean(),unit='percentage points',t=t2.statistic,p=t2.pvalue,decision='Reject H0' if t2.pvalue<.05 else 'Do not reject H0')]);results.to_csv(P/'test_results.csv',index=False)
# Confidence intervals and standardized effect sizes (lecture slide 13).
change=a-b
se1=stats.sem(change); df1=len(change)-1
v1=small.var(ddof=1)/len(small); v2=large.var(ddof=1)/len(large)
se2=np.sqrt(v1+v2); df2=(v1+v2)**2/(v1**2/(len(small)-1)+v2**2/(len(large)-1))
pooled=np.sqrt(((len(small)-1)*small.var(ddof=1)+(len(large)-1)*large.var(ddof=1))/(len(small)+len(large)-2))
results['ci95_low']=[change.mean()-stats.t.ppf(.975,df1)*se1,small.mean()-large.mean()-stats.t.ppf(.975,df2)*se2]
results['ci95_high']=[change.mean()+stats.t.ppf(.975,df1)*se1,small.mean()-large.mean()+stats.t.ppf(.975,df2)*se2]
results['standardized_effect']=[change.mean()/change.std(ddof=1),(small.mean()-large.mean())/pooled]
results['effect_definition']=['Paired Cohen dz','Independent Cohen d (pooled SD)']
results.to_csv(P/'test_results.csv',index=False)
print(results[['test','ci95_low','ci95_high','standardized_effect']].to_string(index=False))
