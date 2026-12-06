import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Nassau Candy — Profitability Dashboard",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# CUSTOM THEME: Soft Pastel Pink Canvas + White Cards + High-Contrast Dark Text
# ==============================================================================
st.markdown(
    """
    <style>
    /* Soft blush-pink page background + dark readable text everywhere */
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #FDF2F6 !important;
        color: #111827 !important;
    }
    section[data-testid="stSidebar"] {
        background-color: #FCE7EF !important;
        color: #111827 !important;
    }
    /* Force dark text on all headings, captions, widget labels, and markdown */
    .stApp h1, .stApp h2, .stApp h3, .stApp h4,
    .stApp p, .stApp span, .stApp label,
    div[data-testid="stMarkdownContainer"],
    div[data-testid="stCaptionContainer"],
    div[data-testid="stWidgetLabel"] p {
        color: #111827 !important;
    }
    div[data-testid="stCaptionContainer"] p {
        color: #4B5563 !important;
    }
    /* Crisp white cards for containers with border=True */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #F3D1DC !important;
        border-radius: 14px !important;
        box-shadow: 0 2px 10px rgba(190, 24, 93, 0.06);
        padding: 12px 16px;
    }
    /* Custom KPI Card */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #F3D1DC;
        border-top: 4px solid #BE185D;
        border-radius: 14px;
        padding: 16px 18px;
        box-shadow: 0 2px 10px rgba(190, 24, 93, 0.06);
        height: 100%;
    }
    .kpi-label {
        font-size: 12.5px;
        font-weight: 700;
        color: #4B5563;
        margin-bottom: 6px;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: 800;
        color: #111827;
        line-height: 1.15;
    }
    .kpi-sub {
        font-size: 12.5px;
        color: #9D174D;
        margin-top: 6px;
        font-weight: 600;
    }
    /* Slicer Pills: clear active vs inactive contrast */
    div[data-testid="stPills"] button {
        border-radius: 999px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        border: 1px solid #F3D1DC !important;
    }
    div[data-testid="stPills"] button[aria-pressed="false"] {
        background-color: #FFF5F8 !important;
        color: #374151 !important;
    }
    div[data-testid="stPills"] button[aria-pressed="false"] p {
        color: #374151 !important;
    }
    div[data-testid="stPills"] button[aria-pressed="true"] {
        background-color: #BE185D !important;
        border-color: #BE185D !important;
        color: #FFFFFF !important;
    }
    div[data-testid="stPills"] button[aria-pressed="true"] p {
        color: #FFFFFF !important;
    }
    /* Tabs styling */
    button[data-baseweb="tab"] {
        font-size: 14px !important;
        font-weight: 700 !important;
        color: #374151 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #BE185D !important;
    }
    /* Reset / Action buttons */
    div.stButton > button {
        background-color: #BE185D !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
    div.stButton > button p {
        color: #FFFFFF !important;
    }
    /* Insight banner */
    .insight-box {
        background-color: #FFF5F8;
        border-left: 4px solid #BE185D;
        padding: 11px 15px;
        border-radius: 8px;
        font-size: 13.5px;
        color: #1F2937 !important;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "axes.edgecolor": "#D1D5DB",
    "axes.labelcolor": "#1F2937",
    "xtick.color": "#374151",
    "ytick.color": "#1F2937",
    "text.color": "#111827",
    "font.size": 10,
})

FACTORY_COORDS = pd.DataFrame([
    {"Factory": "Lot's O' Nuts", "lat": 32.881893, "lon": -111.768036},
    {"Factory": "Wicked Choccy's", "lat": 32.076176, "lon": -81.088371},
    {"Factory": "Sugar Shack", "lat": 48.119140, "lon": -96.181150},
    {"Factory": "Secret Factory", "lat": 41.446333, "lon": -90.565487},
    {"Factory": "The Other Factory", "lat": 35.117500, "lon": -89.971107},
])


@st.cache_data
def load_data(path: str = "nassau_cleaned.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df


def build_product_summary(df: pd.DataFrame, margin_target: float) -> pd.DataFrame:
    total_sales = df["Sales"].sum()
    total_profit = df["Gross Profit"].sum()

    prod = (
        df.groupby(["Product Name", "Division", "Factory"], as_index=False)
        .agg(
            Orders=("Order ID", "nunique"),
            Units=("Units", "sum"),
            Sales=("Sales", "sum"),
            Cost=("Cost", "sum"),
            Gross_Profit=("Gross Profit", "sum"),
        )
    )
    prod["Margin_Pct"] = np.where(prod["Sales"] > 0, (prod["Gross_Profit"] / prod["Sales"]) * 100, 0.0)
    prod["Profit_per_Unit"] = np.where(prod["Units"] > 0, prod["Gross_Profit"] / prod["Units"], 0.0)
    prod["Sales_Share_Pct"] = (prod["Sales"] / total_sales * 100) if total_sales > 0 else 0.0
    prod["Profit_Share_Pct"] = (prod["Gross_Profit"] / total_profit * 100) if total_profit > 0 else 0.0

    median_units = prod["Units"].median() if not prod.empty else 0

    def action_label(row):
        m = row["Margin_Pct"]
        if m < 25:
            return "Urgent: Increase Price or Drop"
        if m < margin_target:
            return "Review Cost / Price"
        if row["Units"] < median_units:
            return "High Margin — Promote More"
        return "Star Product — Keep Growing"

    prod["Business Action"] = prod.apply(action_label, axis=1)
    return prod.sort_values("Gross_Profit", ascending=False).reset_index(drop=True)


def kpi_card(title: str, value: str, subtitle: str):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{title}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def reset_filters():
    for k in ["s_year", "s_div", "s_reg", "s_fac", "s_product", "s_margin"]:
        if k in st.session_state:
            del st.session_state[k]


df = load_data()

all_years = sorted(df["Order Year"].unique().tolist())
all_divisions = sorted(df["Division"].unique().tolist())
all_regions = sorted(df["Region"].unique().tolist())
all_factories = sorted(df["Factory"].unique().tolist())
all_products = sorted(df["Product Name"].unique().tolist())

# ==============================================================================
# HEADER + RESET BUTTON
# ==============================================================================
h1, h2 = st.columns([5, 1])
with h1:
    st.markdown("## 🍬 Nassau Candy — Business Profitability Dashboard")
    st.caption("One-click interactive view of which products earn money, where costs are too high, and where our profits depend.")
with h2:
    st.write("")
    if st.button("Reset All Filters", width="stretch"):
        reset_filters()
        st.rerun()

# ==============================================================================
# 1-CLICK SLICERS + PRODUCT DROPDOWN
# ==============================================================================
with st.container(border=True):
    s1, s2, s3 = st.columns([1.0, 1.3, 1.5])
    with s1:
        sel_years = st.pills(
            "Year",
            options=all_years,
            default=all_years,
            selection_mode="multi",
            key="s_year",
        )
    with s2:
        sel_divisions = st.pills(
            "Category (Division)",
            options=all_divisions,
            default=all_divisions,
            selection_mode="multi",
            key="s_div",
        )
    with s3:
        sel_regions = st.pills(
            "Sales Region",
            options=all_regions,
            default=all_regions,
            selection_mode="multi",
            key="s_reg",
        )

    s4, s5, s6 = st.columns([2.2, 1.1, 1.2])
    with s4:
        sel_factories = st.pills(
            "Factory",
            options=all_factories,
            default=all_factories,
            selection_mode="multi",
            key="s_fac",
        )
    with s5:
        margin_target = st.slider(
            "Minimum Healthy Margin (%)",
            min_value=15,
            max_value=80,
            value=50,
            step=5,
            key="s_margin",
        )
    with s6:
        sel_product = st.selectbox(
            "Product Name",
            options=["All Products"] + all_products,
            index=0,
            key="s_product",
        )

# Apply Filters
mask = (
    df["Order Year"].isin(sel_years)
    & df["Division"].isin(sel_divisions)
    & df["Region"].isin(sel_regions)
    & df["Factory"].isin(sel_factories)
)
if sel_product != "All Products":
    mask = mask & (df["Product Name"] == sel_product)

fdf = df[mask].copy()

if fdf.empty:
    if sel_product != "All Products":
        p_info = df[df["Product Name"] == sel_product].iloc[0]
        st.warning(
            f"**{sel_product}** belongs to Category **{p_info['Division']}** and Factory **{p_info['Factory']}**, "
            f"which is currently deselected in the buttons above."
        )
        if st.button(f"Show {sel_product} Only (Clear Other Filters)"):
            st.session_state["s_year"] = all_years
            st.session_state["s_div"] = all_divisions
            st.session_state["s_reg"] = all_regions
            st.session_state["s_fac"] = all_factories
            st.rerun()
    else:
        st.warning("No data matches your current filter selection. Click **Reset All Filters** above.")
    st.stop()

# ==============================================================================
# TOP KPI CARDS
# ==============================================================================
tot_sales = fdf["Sales"].sum()
tot_profit = fdf["Gross Profit"].sum()
tot_cost = fdf["Cost"].sum()
tot_units = int(fdf["Units"].sum())
tot_orders = int(fdf["Order ID"].nunique())
overall_margin = (tot_profit / tot_sales) * 100 if tot_sales > 0 else 0.0

prod_df = build_product_summary(fdf, margin_target)
at_risk_count = int((prod_df["Margin_Pct"] < margin_target).sum())

st.write("")
k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    kpi_card("Total Revenue", f"${tot_sales:,.0f}", f"From {tot_orders:,} customer orders")
with k2:
    kpi_card("Total Profit", f"${tot_profit:,.0f}", f"Manufacturing cost: ${tot_cost:,.0f}")
with k3:
    kpi_card("Profit Margin", f"{overall_margin:.1f}%", f"${overall_margin/100:.2f} profit per $1 sale")
with k4:
    kpi_card("Units Sold", f"{tot_units:,}", f"Across {len(prod_df)} active product(s)")
with k5:
    kpi_card("Low-Margin Alerts", f"{at_risk_count} / {len(prod_df)}", f"Products below {margin_target}% target")

st.write("")

# ==============================================================================
# CLEAN BUSINESS TABS (Non-IT Friendly)
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "Product Winners & Risks",
    "Category & Cost Check",
    "Profit Dependency & Monthly Trend",
    "Factory Overview & Map",
])

# ------------------------------------------------------------------------------
# TAB 1: Product Winners & Risks
# ------------------------------------------------------------------------------
with tab1:
    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("#### Which Products Bring the Most Profit ($)?")
            p_prof = prod_df.sort_values("Gross_Profit", ascending=True)
            fig, ax = plt.subplots(figsize=(6.8, 5.2))
            med_prof = p_prof["Gross_Profit"].median()
            bar_cols = ["#BE185D" if v >= med_prof else "#F472B6" for v in p_prof["Gross_Profit"]]
            bars = ax.barh(p_prof["Product Name"], p_prof["Gross_Profit"], color=bar_cols, height=0.62)
            ax.set_xlabel("Total Profit ($)")
            ax.set_xlim(0, max(p_prof["Gross_Profit"].max() * 1.22, 10))
            ax.bar_label(bars, fmt="$%.0f", padding=5, fontsize=8.5, color="#111827")
            ax.grid(axis="x", linestyle="--", alpha=0.35)
            ax.grid(axis="y", visible=False)
            sns.despine(left=True, bottom=True)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            st.markdown("#### How Much Margin (%) Does Each Product Keep?")
            p_marg = prod_df.sort_values("Margin_Pct", ascending=True)
            colors = [
                "#E11D48" if m < margin_target else ("#F59E0B" if m < overall_margin else "#10B981")
                for m in p_marg["Margin_Pct"]
            ]
            fig, ax = plt.subplots(figsize=(6.8, 5.2))
            bars = ax.barh(p_marg["Product Name"], p_marg["Margin_Pct"], color=colors, height=0.62)
            ax.axvline(overall_margin, color="#374151", linestyle="--", linewidth=1.3, zorder=1, label=f"Selected Avg ({overall_margin:.1f}%)")
            ax.axvline(margin_target, color="#E11D48", linestyle=":", linewidth=1.6, zorder=1, label=f"Healthy Target ({margin_target}%)")
            ax.set_xlabel("Profit Margin (%)")
            ax.set_xlim(0, 96)
            labels = ax.bar_label(bars, fmt="%.1f%%", padding=5, fontsize=8.5, color="#111827")
            for lbl in labels:
                lbl.set_bbox(dict(facecolor="white", edgecolor="none", alpha=0.88, pad=1.0))
                lbl.set_zorder(4)
            ax.legend(loc="lower right", frameon=True, fontsize=8.5)
            ax.grid(axis="x", linestyle="--", alpha=0.35)
            ax.grid(axis="y", visible=False)
            sns.despine(left=True, bottom=True)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    top_prod = prod_df.iloc[0]["Product Name"]
    low_prod = prod_df.sort_values("Margin_Pct").iloc[0]
    st.markdown(
        f"""<div class="insight-box">
        <b>Key Takeaway:</b> <b>{top_prod}</b> earns the highest total profit, while
        <b>{low_prod['Product Name']}</b> keeps <b>{low_prod['Margin_Pct']:.1f}%</b> margin
        (${low_prod['Profit_per_Unit']:.2f} per unit) — status: <b>{low_prod['Business Action']}</b>.
        </div>""",
        unsafe_allow_html=True,
    )
    st.write("")

    with st.container(border=True):
        st.markdown("#### Complete Product Scorecard & Recommended Action")
        show_cols = [
            "Product Name", "Division", "Factory", "Units", "Sales",
            "Cost", "Gross_Profit", "Margin_Pct", "Profit_per_Unit", "Profit_Share_Pct", "Business Action",
        ]
        renamed = prod_df[show_cols].rename(columns={
            "Sales": "Revenue ($)",
            "Cost": "Cost ($)",
            "Gross_Profit": "Profit ($)",
            "Margin_Pct": "Margin (%)",
            "Profit_per_Unit": "Profit / Unit ($)",
            "Profit_Share_Pct": "Share of Profit (%)",
        })
        st.dataframe(
            renamed.style.format({
                "Revenue ($)": "${:,.2f}",
                "Cost ($)": "${:,.2f}",
                "Profit ($)": "${:,.2f}",
                "Margin (%)": "{:.1f}%",
                "Profit / Unit ($)": "${:,.2f}",
                "Share of Profit (%)": "{:.1f}%",
            }),
            width="stretch",
            hide_index=True,
        )

# ------------------------------------------------------------------------------
# TAB 2: Category & Cost Check
# ------------------------------------------------------------------------------
with tab2:
    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("#### Revenue vs Profit Share by Category")
            div_df = (
                fdf.groupby("Division", as_index=False)
                .agg(Sales=("Sales", "sum"), Gross_Profit=("Gross Profit", "sum"), Cost=("Cost", "sum"))
            )
            div_df["Revenue (%)"] = div_df["Sales"] / tot_sales * 100
            div_df["Profit (%)"] = div_df["Gross_Profit"] / tot_profit * 100
            div_melt = div_df.melt(id_vars="Division", value_vars=["Revenue (%)", "Profit (%)"], var_name="Type", value_name="Share (%)")

            fig, ax = plt.subplots(figsize=(6.5, 4.6))
            sns.barplot(data=div_melt, x="Division", y="Share (%)", hue="Type", palette=["#F472B6", "#BE185D"], ax=ax)
            ax.set_ylim(0, 114)
            ax.set_xlabel("")
            for cont in ax.containers:
                ax.bar_label(cont, fmt="%.1f%%", padding=3, fontsize=9, color="#111827")
            ax.legend(title="", frameon=True)
            sns.despine(left=True)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            st.markdown("#### Sales vs Manufacturing Cost (Spot High-Cost Items)")
            fig, ax = plt.subplots(figsize=(6.5, 4.6))
            if len(prod_df) > 1:
                sns.scatterplot(
                    data=prod_df,
                    x="Cost",
                    y="Sales",
                    hue="Division",
                    size="Units",
                    sizes=(80, 520),
                    alpha=0.85,
                    palette={"Chocolate": "#BE185D", "Other": "#F97316", "Sugar": "#10B981"},
                    edgecolor="white",
                    linewidth=1,
                    ax=ax,
                )
            else:
                sns.scatterplot(
                    data=prod_df,
                    x="Cost",
                    y="Sales",
                    hue="Division",
                    s=220,
                    palette={"Chocolate": "#BE185D", "Other": "#F97316", "Sugar": "#10B981"},
                    edgecolor="white",
                    linewidth=1,
                    ax=ax,
                )
            max_c = max(prod_df["Cost"].max(), 100)
            x_line = np.linspace(0, max_c * 1.12, 100)
            if margin_target < 99:
                ax.plot(x_line, x_line / (1 - margin_target / 100), linestyle=":", color="#E11D48", linewidth=1.6, label=f"{margin_target}% Target Line")
            for _, r in prod_df.iterrows():
                if r["Margin_Pct"] < margin_target or r["Gross_Profit"] == prod_df["Gross_Profit"].max():
                    ax.annotate(
                        r["Product Name"].replace("Wonka Bar - ", ""),
                        xy=(r["Cost"], r["Sales"]),
                        xytext=(6, 6),
                        textcoords="offset points",
                        fontsize=8,
                        color="#111827",
                    )
            ax.set_xlabel("Total Manufacturing Cost ($)")
            ax.set_ylabel("Total Sales ($)")
            ax.legend(fontsize=8, frameon=True)
            sns.despine()
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    st.markdown(
        f"""<div class="insight-box">
        <b>How to read the right chart:</b> Products sitting <b>below</b> the red dotted line have costs too high relative to their selling price
        (below your <b>{margin_target}%</b> healthy margin target).
        </div>""",
        unsafe_allow_html=True,
    )
    st.write("")

    with st.container(border=True):
        st.markdown(f"#### Products Below {margin_target}% Target Margin")
        flagged = prod_df[prod_df["Margin_Pct"] < margin_target]
        if flagged.empty:
            st.success(f"Great news — all selected products meet your {margin_target}% margin target!")
        else:
            st.dataframe(
                flagged[["Product Name", "Division", "Factory", "Units", "Sales", "Cost", "Gross_Profit", "Margin_Pct", "Business Action"]].rename(columns={
                    "Sales": "Revenue ($)",
                    "Cost": "Cost ($)",
                    "Gross_Profit": "Profit ($)",
                    "Margin_Pct": "Margin (%)",
                }).style.format({
                    "Revenue ($)": "${:,.2f}",
                    "Cost ($)": "${:,.2f}",
                    "Profit ($)": "${:,.2f}",
                    "Margin (%)": "{:.1f}%",
                }),
                width="stretch",
                hide_index=True,
            )

# ------------------------------------------------------------------------------
# TAB 3: Profit Dependency & Monthly Trend
# ------------------------------------------------------------------------------
with tab3:
    pareto = prod_df.sort_values("Gross_Profit", ascending=False).copy()
    pareto["Cum_Profit_Pct"] = pareto["Gross_Profit"].cumsum() / tot_profit * 100
    pareto["Short_Name"] = pareto["Product Name"].str.replace("Wonka Bar - ", "", regex=False)
    n_for_80 = min(int((pareto["Cum_Profit_Pct"] <= 80).sum()) + 1, len(pareto))

    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("#### Do a Few Products Carry the Whole Business? (80/20 View)")
            fig, ax1 = plt.subplots(figsize=(6.8, 4.7))
            bar_colors = ["#BE185D" if i < n_for_80 else "#FBCFE8" for i in range(len(pareto))]
            ax1.bar(pareto["Short_Name"], pareto["Gross_Profit"], color=bar_colors)
            ax1.set_ylabel("Total Profit ($)", color="#9D174D", fontweight="bold")
            ax1.tick_params(axis="x", rotation=45)
            plt.setp(ax1.get_xticklabels(), ha="right", fontsize=8)
            ax1.grid(axis="x", visible=False)

            ax2 = ax1.twinx()
            ax2.plot(pareto["Short_Name"], pareto["Cum_Profit_Pct"], color="#111827", marker="o", linewidth=2, label="Cumulative % of Profit")
            ax2.axhline(80, color="#10B981", linestyle="--", linewidth=1.4, label="80% Profit Mark")
            ax2.set_ylabel("Cumulative Profit (%)", fontweight="bold")
            ax2.set_ylim(0, 108)
            ax2.grid(False)
            ax2.legend(loc="center right", fontsize=8)
            sns.despine(right=False)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            st.markdown("#### Monthly Revenue & Profit Margin Trend")
            monthly = fdf.groupby("Order Month", as_index=False).agg(Sales=("Sales", "sum"), Gross_Profit=("Gross Profit", "sum"))
            monthly["Margin_Pct"] = monthly["Gross_Profit"] / monthly["Sales"] * 100

            fig, ax1 = plt.subplots(figsize=(6.8, 4.7))
            ax1.bar(monthly["Order Month"], monthly["Sales"], color="#FBCFE8", label="Monthly Revenue ($)")
            ax1.set_ylabel("Revenue ($)", color="#9D174D", fontweight="bold")
            ax1.tick_params(axis="x", rotation=45)
            plt.setp(ax1.get_xticklabels(), ha="right", fontsize=8)
            ax1.grid(axis="x", visible=False)

            ax2 = ax1.twinx()
            ax2.plot(monthly["Order Month"], monthly["Margin_Pct"], color="#BE185D", marker="o", linewidth=2.2, label="Profit Margin (%)")
            ax2.set_ylabel("Profit Margin (%)", color="#BE185D", fontweight="bold")
            ax2.set_ylim(max(0, monthly["Margin_Pct"].min() - 4), min(100, monthly["Margin_Pct"].max() + 4))
            ax2.grid(False)

            l1, lb1 = ax1.get_legend_handles_labels()
            l2, lb2 = ax2.get_legend_handles_labels()
            ax1.legend(l1 + l2, lb1 + lb2, loc="upper left", fontsize=8)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    st.markdown(
        f"""<div class="insight-box">
        <b>Business Risk Insight:</b> Just <b>{n_for_80} out of {len(pareto)}</b> active products generate over <b>80%</b> of your filtered profit.
        </div>""",
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------------------
# TAB 4: Factory Overview & Map
# ------------------------------------------------------------------------------
with tab4:
    fac_df = (
        fdf.groupby("Factory", as_index=False)
        .agg(Products=("Product Name", "nunique"), Units=("Units", "sum"), Sales=("Sales", "sum"), Gross_Profit=("Gross Profit", "sum"))
    )
    fac_df["Profit_Share_Pct"] = fac_df["Gross_Profit"] / tot_profit * 100
    fac_df["Margin_Pct"] = fac_df["Gross_Profit"] / fac_df["Sales"] * 100
    fac_df = fac_df.merge(FACTORY_COORDS, on="Factory", how="left").sort_values("Profit_Share_Pct", ascending=True)

    c1, c2 = st.columns([1.15, 1])
    with c1:
        with st.container(border=True):
            st.markdown("#### Which Factories Generate Our Profit?")
            fig, ax = plt.subplots(figsize=(6.8, 4.3))
            f_cols = ["#E11D48" if m < margin_target else "#BE185D" for m in fac_df["Margin_Pct"]]
            bars = ax.barh(fac_df["Factory"], fac_df["Profit_Share_Pct"], color=f_cols, height=0.58)
            ax.set_xlabel("Share of Total Profit (%)")
            ax.set_xlim(0, 118)
            labels = [f"{s:.1f}% ({p} products, {m:.1f}% margin)" for s, p, m in zip(fac_df["Profit_Share_Pct"], fac_df["Products"], fac_df["Margin_Pct"])]
            ax.bar_label(bars, labels=labels, padding=5, fontsize=8.5, color="#111827")
            ax.grid(axis="x", linestyle="--", alpha=0.35)
            ax.grid(axis="y", visible=False)
            sns.despine(left=True, bottom=True)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            st.markdown("#### Factory Locations Across the US")
            st.map(fac_df[["lat", "lon"]].dropna(), zoom=3)

    with st.container(border=True):
        st.markdown("#### Factory Summary Table")
        st.dataframe(
            fac_df.sort_values("Profit_Share_Pct", ascending=False)[["Factory", "Products", "Units", "Sales", "Gross_Profit", "Margin_Pct", "Profit_Share_Pct"]].rename(columns={
                "Sales": "Revenue ($)",
                "Gross_Profit": "Profit ($)",
                "Margin_Pct": "Margin (%)",
                "Profit_Share_Pct": "Profit Share (%)",
            }).style.format({
                "Revenue ($)": "${:,.2f}",
                "Profit ($)": "${:,.2f}",
                "Margin (%)": "{:.1f}%",
                "Profit Share (%)": "{:.1f}%",
            }),
            width="stretch",
            hide_index=True,
        )
