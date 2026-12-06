# Product Line Profitability & Margin Performance Analysis — Nassau Candy Distributor

**Executive Research Report & Strategic Recommendations**

---

## 1. Executive Summary

An end-to-end profitability, cost-structure, and concentration analysis was conducted on **Nassau Candy Distributor** order records (`2024-01-02` to `2025-12-31`). After removing 313 exact duplicate line-items (excluding `Row ID`) from the raw `10,194` rows, the validated dataset comprises **`9,881` order lines**, **`8,549` unique orders**, and **`37,667` units sold** across **15 products**, **3 divisions**, and **5 manufacturing facilities**.

| Metric | Value (Cleaned Dataset) |
| :--- | :--- |
| **Total Revenue (Sales)** | **\$138,284.12** |
| **Total Manufacturing Cost** | **\$47,207.71** |
| **Total Gross Profit** | **\$91,076.41** |
| **Overall Gross Margin** | **65.86%** |
| **Total Units Sold** | **37,667** |
| **Unique Orders** | **8,549** |

### Headline Business Findings
1. **Extreme Profit Concentration (95% Dependency):** Just **5 Chocolate products (33% of catalog)** produced by **2 factories** (`Lot's O' Nuts` and `Wicked Choccy's`) generate **94.93% of total gross profit** (\$86,458.23).
2. **Severe Margin Trap (`Kazookles`):** `Kazookles` generates **\$1,205.75** in sales across 371 units, yet consumes **\$1,113.00** in manufacturing cost—leaving only **\$92.75** in gross profit (**7.69% margin**, **\$0.25 profit/unit**).
3. **Under-Leveraged High-Margin Winners (`Sugar` Division):** `Everlasting Gobstopper` (**80.00% margin**, \$8.00/unit) and `Hair Toffee` (**77.78% margin**, \$3.50/unit) deliver the highest unit economics in the catalog but account for only **13** and **17** units sold respectively.
4. **Operational Overhead Without Return (`Sugar Shack`):** `Sugar Shack` manufactures **5 distinct SKUs** (`Fizzy Lifting Drinks`, `Laffy Taffy`, `SweeTARTS`, `Nerds`, `Fun Dip`) yet contributes only **\$121.23 (0.13%)** of company profit across 107 total units.

---

## 2. Data Cleaning & Validation Methodology

All cleaning steps were implemented and verified on `Nassau Candy Distributor.csv` to produce `nassau_cleaned.csv`:
- **Deduplication:** Checking all columns excluding `Row ID` identified **313 duplicate line-items** (`10,194` → `9,881` rows), after which `Row ID` was re-indexed sequentially (`1` to `9,881`).
- **Numeric & Accounting Integrity:** Zero missing values (`0` nulls), zero negative/zero `Sales` or `Units`, and `100%` arithmetic consistency (`|Sales - Cost - Gross Profit| <= 0.05` across all rows).
- **Date Standardization:** Parsed `Order Date` (`2024-01-02` to `2025-12-31`) and `Ship Date` (`2026-06-30` to `2030-06-28`) with `%d-%m-%Y` (`dayfirst=True`). *Note: Because `Ship Date` values are shifted 2.5–4.5 years ahead of `Order Date`, shipping duration metrics were excluded from profitability conclusions.*
- **Label & Geography Standardization:** Standardized `"Wonka Bar -Scrumdiddlyumptious"` to `"Wonka Bar - Scrumdiddlyumptious"`, restored missing leading zeros on 449 US 4-digit postal codes (`zfill(5)`), and joined all 15 products to their assigned manufacturing facilities. *(Note: `Fizzy Lifting Drinks` appears under `Sugar` in the CSV rather than `Other` as listed in the reference correlation table; CSV classification was preserved.)*

---

## 3. Product-Level Profitability Leaderboard

| Product Name | Division | Factory | Units | Sales (\$) | Cost (\$) | Profit (\$) | Margin (%) | Profit/Unit (\$) | Profit Share (%) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wonka Bar - Scrumdiddlyumptious | Chocolate | Lot's O' Nuts | 7,508 | 27,028.80 | 8,258.80 | 18,770.00 | 69.44% | 2.50 | 20.61% |
| Wonka Bar - Triple Dazzle Caramel | Chocolate | Wicked Choccy's | 7,373 | 27,648.75 | 9,584.90 | 18,063.85 | 65.33% | 2.45 | 19.83% |
| Wonka Bar - Milk Chocolate | Chocolate | Wicked Choccy's | 8,079 | 26,256.75 | 9,210.06 | 17,046.69 | 64.92% | 2.11 | 18.72% |
| Wonka Bar - Nutty Crunch Surprise | Chocolate | Lot's O' Nuts | 6,561 | 22,897.89 | 6,561.00 | 16,336.89 | 71.35% | 2.49 | 17.94% |
| Wonka Bar - Fudge Mallows | Chocolate | Lot's O' Nuts | 6,767 | 24,361.20 | 8,120.40 | 16,240.80 | 66.67% | 2.40 | 17.83% |
| Lickable Wallpaper | Other | Secret Factory | 393 | 7,860.00 | 3,930.00 | 3,930.00 | 50.00% | 10.00 | 4.32% |
| Wonka Gum | Other | Secret Factory | 478 | 597.50 | 286.80 | 310.70 | 52.00% | 0.65 | 0.34% |
| Everlasting Gobstopper | Sugar | Secret Factory | 13 | 130.00 | 26.00 | 104.00 | 80.00% | 8.00 | 0.11% |
| **Kazookles** | **Other** | **The Other Factory** | **371** | **1,205.75** | **1,113.00** | **92.75** | **7.69%** | **0.25** | **0.10%** |
| Hair Toffee | Sugar | The Other Factory | 17 | 76.50 | 17.00 | 59.50 | 77.78% | 3.50 | 0.07% |
| Fizzy Lifting Drinks | Sugar | Sugar Shack | 21 | 78.75 | 31.50 | 47.25 | 60.00% | 2.25 | 0.05% |
| Laffy Taffy | Sugar | Sugar Shack | 27 | 53.73 | 20.25 | 33.48 | 62.31% | 1.24 | 0.04% |
| SweeTARTS | Sugar | Sugar Shack | 41 | 61.50 | 32.80 | 28.70 | 46.67% | 0.70 | 0.03% |
| Nerds | Sugar | Sugar Shack | 10 | 15.00 | 8.00 | 7.00 | 46.67% | 0.70 | 0.01% |
| Fun Dip | Sugar | Sugar Shack | 8 | 12.00 | 7.20 | 4.80 | 40.00% | 0.60 | 0.01% |

---

## 4. Division, Factory & Margin Volatility Insights

### Division Performance
| Division | Orders | Units | Revenue Share (%) | Profit Share (%) | Avg Gross Margin (%) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Chocolate** | 8,205 | 36,288 | 92.70% | 94.93% | **67.44%** |
| **Other** | 304 | 1,242 | 6.99% | 4.76% | **44.84%** |
| **Sugar** | 40 | 137 | 0.31% | 0.31% | **66.61%** |

- **Revenue vs. Profit Imbalance:** `Other` consumes **6.99%** of company revenue yet returns only **4.76%** of profit due to `Kazookles` (7.69% margin) and `Lickable Wallpaper` (50.00% margin).
- **Margin Volatility Driver (Product-Mix Effect):** Each product exhibits a fixed unit price and unit cost (zero intra-product margin variance). Consequently, month-to-month company margin fluctuations occur strictly when `Other`-division sales rise or fall as a percentage of monthly revenue.

### Factory & Regional Dependency
- **Factory Concentration:** `Lot's O' Nuts` (**56.38%** of profit, 69.12% margin) and `Wicked Choccy's` (**38.55%** of profit, 65.13% margin) carry **94.93%** of total profitability. Conversely, `The Other Factory` operates at an **11.87%** margin and `Sugar Shack` spreads 5 SKUs across just **0.13%** of profit.
- **Regional Stability:** All four regions (`Pacific` 32.63% profit share, `Atlantic` 28.84%, `Interior` 22.81%, `Gulf` 15.72%) maintain consistent ~65.4%–66.4% margins, confirming that margin risk is driven by **product mix and cost structure**, not geography.

---

## 5. Strategic Recommendations

1. **Discontinue or Urgently Reprice `Kazookles`:** At **7.69% margin** (\$0.25/unit), `Kazookles` erodes `Other` division efficiency. Either raise unit price from \$3.25 to ~\$6.00+ / cut manufacturing cost below \$1.60, or discontinue the SKU.
2. **Renegotiate `Lickable Wallpaper` Cost:** As the #6 revenue product (\$7,860), reducing manufacturing cost from 50% (\$10/unit) to ~35% (\$7/unit) would add **~+\$1,179** in pure gross profit without requiring extra sales volume.
3. **Scale High-Margin `Sugar` Gems:** Launch promotional bundles pairing top `Wonka Bars` with `Everlasting Gobstopper` (**80.0% margin**) and `Hair Toffee` (**77.8% margin**) to diversify away from 95% Chocolate dependency.
4. **Rationalize `Sugar Shack` Portfolio:** Evaluate consolidating or discontinuing ultra-low-volume SKUs (`Fun Dip` \$4.80 profit, `Nerds` \$7.00 profit, `SweeTARTS` \$28.70 profit) to eliminate multi-SKU production complexity.
5. **De-Risk Chocolate Supply Chain:** Establish secondary production contingency plans across `Lot's O' Nuts` (AZ) and `Wicked Choccy's` (GA), as any disruption to those 2 facilities threatens ~95% of company profit.
