# Nassau Candy Distributor — Profitability & Margin Dashboard

Interactive Power-BI-style **Streamlit** web application and Exploratory Data Analysis project analyzing product-line profitability, cost structure, margin risk, and Pareto profit concentration for Nassau Candy Distributor.
## Project Discription
Conducted an end-to-end Product Line Profitability & Margin Performance Analysis on Nassau Candy Distributor sales records (10,194 raw rows → 9,881 cleaned order lines across 8,549 unique orders, 2024–2025). Using Python, Pandas, Matplotlib, Seaborn, and an interactive Streamlit dashboard, the project uncovers:

Overall Performance: $138,284.12 total sales, $91,076.41 gross profit, and a 65.86% overall gross margin.
Profit Concentration (Pareto Risk): Just 5 Chocolate products across 2 factories (Lot's O' Nuts and Wicked Choccy's) generate 94.93% of total company profit.
Margin Trap: Kazookles generates $1,205.75 in revenue but retains only 7.69% margin ($0.25/unit), dragging down the Other division (44.84% avg margin).
Growth Opportunity: High-margin Sugar products like Everlasting Gobstopper (80.0%) and Hair Toffee (77.8%) have minimal sales volume and represent strong bundling/promotion opportunities.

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
