# Nassau Candy Distributor — Profitability & Margin Dashboard

Interactive Power-BI-style **Streamlit** web application and Exploratory Data Analysis project analyzing product-line profitability, cost structure, margin risk, and Pareto profit concentration for Nassau Candy Distributor.

## Key Features
- **1-Click Slicers:** Filter live by Year, Division, Sales Region, Factory, Product Name dropdown, and Minimum Healthy Margin (%) threshold slider.
- **Executive KPI Cards:** Total Revenue, Total Profit, Profit Margin (%), Units Sold, and Low-Margin Alerts.
- **4 Analytical Views:**
  1. **Product Winners & Risks** (Profit & Margin Leaderboards + Actionable Scorecard)
  2. **Category & Cost Check** (Division Revenue vs Profit Share + Cost vs Sales Diagnostics)
  3. **Profit Dependency & Monthly Trend** (80/20 Pareto Chart + Monthly Margin Trend)
  4. **Factory Overview & Map** (Factory Profit Share + US Factory Coordinates Map)

## Project Files
- `app.py` — Streamlit interactive dashboard
- `nassau_cleaned.csv` — Cleaned & validated dataset (9,881 order lines)
- `nasscu.ipynb` — Step-by-step EDA notebook using Matplotlib & Seaborn
- `report.md` — Executive summary & strategic recommendations
- `requirements.txt` — Python dependencies

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
