"""Recreate a synthetic matched seller-month panel. No real seller data."""
from pathlib import Path
import numpy as np
import pandas as pd
P=Path(__file__).resolve().parent
rng=np.random.default_rng(322026)
# The brief quotes ~85bn KZT in 2025 delivery subsidies and >150m orders.
# 85bn/150m = ~567 KZT/order is a rough scale proxy, not an actual seller fee.
rows=[]
for i in range(120):
    cat=rng.choice(['Beauty','Electronics','Home','Clothing'])
    city=rng.choice(['Almaty','Astana','Shymkent','Aktobe'])
    size='Small' if i<60 else 'Large'
    base_price=rng.uniform(3200,7800) if size=='Small' else rng.uniform(13000,28000)
    gross=rng.uniform(.19,.35)
    base_fee=567*rng.uniform(.80,1.20)
    for m in range(1,7):
        orders=int(rng.integers(20,180))
        price=round(base_price*rng.uniform(.92,1.08),2)
        cost=round(price*(1-gross),2)
        fee=round(base_fee*rng.uniform(.92,1.08),2)
        # Illustrative change; not an observed tariff schedule.
        for y in [2025,2026]:
            uplift=0 if y==2025 else rng.uniform(110,330)
            f=round(fee+uplift,2)
            net=round(price-cost-f,2)
            rows.append(dict(seller_id=f'S{i+1:03}',month=f'{y}-{m:02}-01',year=y,city=city,category=cat,order_size=size,orders=orders,avg_order_value_kzt=price,non_delivery_cost_kzt=cost,delivery_cost_kzt=f,profit_per_order_kzt=net,profit_margin_pct=round(100*net/price,4)))
df=pd.DataFrame(rows)
raw=df.copy(); raw.loc[3,'city']=' almaty ' if raw.loc[3,'city']=='Almaty' else ' '+raw.loc[3,'city'].lower()+' '; raw.loc[19,'category']=raw.loc[19,'category'].upper();raw.loc[44,'city']=None;raw.loc[77,'profit_per_order_kzt']=None
raw=pd.concat([raw,raw.iloc[[8,38,100,250]]],ignore_index=True);raw.to_csv(P/'data_raw.csv',index=False)
