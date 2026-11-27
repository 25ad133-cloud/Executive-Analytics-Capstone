# Executive Analytics Capstone — Sales Dashboard

A simple interactive executive dashboard for sales analysis built with Streamlit and pandas. It uses **synthetic sample data** (not real business records).

## Features
- Revenue, profit, units sold, and profit margin KPI cards
- Filters for date, product, region, and sales channel
- Monthly revenue trend
- Revenue by product and region
- Filtered data table and CSV download

## Run locally
1. Install Python 3.9+.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

## Dataset
`data/sales.csv` contains generated demo records for 2025. Values are illustrative.

## Suggested capstone report
- Business question: What products and regions drive sales and profitability?
- KPIs: revenue, profit, units, profit margin.
- Analysis: monthly trend, product mix, regional comparison.
- Recommendation: use the dashboard findings to propose sales and margin improvements.
