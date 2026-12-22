# Demand-Driven Pricing & Revenue Optimization

Personal portfolio demonstration for Sanjay C. AI-assisted implementation using reproducible synthetic data, not real business records.

## Run
Install dependencies with pip install -r requirements.txt, then run python generate_data.py and python analysis.py. The generator creates bike_share.csv. SQL examples are in analysis.sql; load cleaned data into MySQL first.

## Validated dataset results
- 239,061 rides
- Revenue: 717,183
- 2024 revenue: 330,987
- 2025 revenue: 386,196
- YoY revenue growth: 16.68%
- 5% price increase at fixed demand: 5% revenue uplift

![Dashboard preview](dashboard.svg)

## Power BI
Import bike_share.csv and monthly_revenue.csv. Add the measures from power_bi_measures.dax individually. Create KPI cards and a monthly revenue chart. The SVG is a static dashboard, not a native Power BI report. No PBIX is included. Pricing scenarios are assumptions, not forecasts.
