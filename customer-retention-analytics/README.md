# Customer Revenue Intelligence & Retention Analytics

Personal portfolio demonstration for Sanjay C. AI-assisted implementation using reproducible synthetic data, not real business records.

## Run
Install dependencies with pip install -r requirements.txt, then run python generate_data.py and python analysis.py. The generator creates retail.csv. SQL examples are in analysis.sql; load cleaned data into MySQL first.

## Validated dataset results
- 50,000 orders
- 989 customers
- Revenue: 7,776,510
- Top 20% customer revenue share: 36.62%
- Average order value: 155.53

![Dashboard preview](dashboard.svg)

## Power BI
Import retail.csv and monthly_revenue.csv. Add the measures from power_bi_measures.dax individually. Create KPI cards and a monthly revenue chart. The SVG is a static dashboard, not a native Power BI report. No PBIX is included. Pricing scenarios are assumptions, not forecasts.
