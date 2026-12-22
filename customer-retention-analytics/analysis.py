import pandas as pd
d = pd.read_csv("retail.csv", parse_dates=["order_date"])
d = d.dropna(subset=["order_id","customer_id","order_date","quantity","unit_price"])
d = d[(d.quantity > 0) & (d.unit_price > 0)].copy()
d["revenue"] = d.quantity * d.unit_price
as_of = d.order_date.max() + pd.Timedelta(days=1)
rfm = d.groupby("customer_id").agg(last_purchase=("order_date","max"), frequency=("order_id","nunique"), monetary=("revenue","sum"))
rfm["recency"] = (as_of-rfm.last_purchase).dt.days
rfm.to_csv("rfm.csv")
d.to_csv("cleaned_retail.csv",index=False)
print("Revenue:",d.revenue.sum(),"AOV:",d.revenue.sum()/d.order_id.nunique())
