"""Simulate seller-months using published 2026 tariffs, not actual merchant records."""
from pathlib import Path
import numpy as np
import pandas as pd
P=Path(__file__).resolve().parent
rng=np.random.default_rng(322026)
# Official Kaspi tariff PDF, effective 2026-01-01, KZT excluding VAT.
# Each row represents a seller-month with identical representative orders.
# Scope: ordinary parcels under 5 kg; excludes tyres and larger parcels.
def tariff_2026(value, service):
    if value < 1000: return 49.14
    if value < 3000: return 149.14
    if value < 5000: return 199.14
    if value < 10000: return 699.14 if service=='City' else 799.14
    return {'City':1099.14,'National':1299.14,'Express':1699.14}[service]
rows=[]
for i in range(120):
    category=rng.choice(['Beauty','Electronics','Home','Clothing'])
    city=rng.choice(['Almaty','Astana','Shymkent','Aktobe'])
    service=rng.choice(['City','National','Express'],p=[.5,.4,.1])
    size='Small' if i<60 else 'Large'
    base_price=rng.uniform(3200,7800) if size=='Small' else rng.uniform(13000,28000)
    gross=rng.uniform(.19,.35)
    weight=round(rng.uniform(.2,4.9),2)
    for m in range(1,7):
        orders=int(rng.integers(20,180)); price=round(base_price*rng.uniform(.92,1.08),2)
        cost=round(price*(1-gross),2)
        current=tariff_2026(price,service)
        # No historical tariff table supplied. Assume 2025 is 70–90% of 2026.
        # This is a sensitivity scenario, NOT an observed historical tariff.
        old=round(current*rng.uniform(.70,.90),2)
        for year,fee in [(2025,old),(2026,current)]:
            profit=round(price-cost-fee,2)
            rows.append(dict(seller_id=f'S{i+1:03}',month=f'{year}-{m:02}-01',year=year,city=city,category=category,order_size=size,delivery_type=service,weight_kg=weight,orders=orders,avg_order_value_kzt=price,non_delivery_cost_kzt=cost,delivery_cost_kzt=fee,profit_per_order_kzt=profit,profit_margin_pct=round(100*profit/price,4)))
raw=pd.DataFrame(rows)
raw.loc[3,'city']=' '+raw.loc[3,'city'].lower()+' '
raw.loc[19,'category']=raw.loc[19,'category'].upper()
raw.loc[44,'city']=None;raw.loc[77,'profit_per_order_kzt']=None
raw=pd.concat([raw,raw.iloc[[8,38,100,250]]],ignore_index=True)
raw.to_csv(P/'data_raw.csv',index=False)
