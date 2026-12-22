import pandas as pd
d = pd.read_csv("bike_share.csv",parse_dates=["date"]).dropna()
d = d[(d.riders >= 0)&(d.price_per_ride >= 0)&(d.cost_per_ride >= 0)].copy()
d["revenue"] = d.riders*d.price_per_ride
d["profit"] = d.revenue-d.riders*d.cost_per_ride
d.to_csv("cleaned_bike_share.csv",index=False)
base = d.revenue.sum()
for elasticity in [0,-0.5,-1,-1.5]:
    change = 0.05
    scenario = base*(1+change)*(1+elasticity*change)
    print(elasticity,scenario,scenario/base-1 if base else None)
