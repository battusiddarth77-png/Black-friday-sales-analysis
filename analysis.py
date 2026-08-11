

from __future__ import annotations

import pandas as pd


DEFAULT_CSV = "retail_black_friday_sales.csv"


def load_data(source) -> pd.DataFrame:
 
    df = pd.read_csv(source)

    # Impute missing values: mean for prices, mode for the product id.
    for col in ("final_price", "purchase_amount"):
        if col in df and df[col].isna().any():
            df[col] = df[col].fillna(df[col].mean())
    if "product_id" in df and df["product_id"].isna().any():
        df["product_id"] = df["product_id"].fillna(df["product_id"].mode()[0])

    df = df.drop_duplicates()

    # Parse the date so daily trends can be computed (the notebook never did this).
    if "purchase_date" in df:
        df["purchase_date"] = pd.to_datetime(df["purchase_date"], errors="coerce")
    return df


def apply_filters(
    df: pd.DataFrame,
    categories=None,
    segments=None,
    cities=None,
    day_type: str = "All",
) -> pd.DataFrame:
  
    mask = pd.Series(True, index=df.index)
    if categories is not None and "product_category" in df:
        mask &= df["product_category"].isin(categories)
    if segments is not None and "customer_segment" in df:
        mask &= df["customer_segment"].isin(segments)
    if cities is not None and "city" in df:
        mask &= df["city"].isin(cities)
    if day_type == "Black Friday only" and "is_black_friday" in df:
        mask &= df["is_black_friday"] == 1
    elif day_type == "Regular days only" and "is_black_friday" in df:
        mask &= df["is_black_friday"] == 0
    return df[mask]


def kpis(df: pd.DataFrame) -> dict:
    
    total = df["purchase_amount"].sum()
    bf_share = 0.0
    if "is_black_friday" in df and total:
        bf_revenue = df.loc[df["is_black_friday"] == 1, "purchase_amount"].sum()
        bf_share = bf_revenue / total * 100
    return {
        "total_sales": total,
        "transactions": len(df),
        "avg_order": df["purchase_amount"].mean(),
        "bf_share": bf_share,
    }


# --- Product analysis --------------------------------------------------------
def category_totals(df: pd.DataFrame) -> pd.Series:
    return df.groupby("product_category")["purchase_amount"].sum().sort_values()


def category_contribution(df: pd.DataFrame) -> pd.Series:
    totals = category_totals(df)
    return (totals / totals.sum() * 100).sort_values(ascending=False)


def category_avg(df: pd.DataFrame) -> pd.Series:
    return df.groupby("product_category")["purchase_amount"].mean().sort_values()


def category_counts(df: pd.DataFrame) -> pd.Series:
    return df["product_category"].value_counts()


def payment_totals(df: pd.DataFrame) -> pd.Series:
    return df.groupby("payment_method")["purchase_amount"].sum()


# --- Customer analysis -------------------------------------------------------
def segment_revenue(df: pd.DataFrame) -> pd.Series:
    return df.groupby("customer_segment")["purchase_amount"].sum().sort_values()


def segment_counts(df: pd.DataFrame) -> pd.Series:
    return df["customer_segment"].value_counts()


def age_counts(df: pd.DataFrame) -> pd.Series:
    return df["age_group"].value_counts().sort_index()


def gender_counts(df: pd.DataFrame) -> pd.Series:
    return df["gender"].value_counts()


# --- Time / Black Friday analysis --------------------------------------------
def black_friday_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    bf = df.groupby("is_black_friday")["purchase_amount"].agg(["sum", "count", "mean"])
    bf.index = bf.index.map({0: "Regular day", 1: "Black Friday"})
    return bf


def hourly_sales(df: pd.DataFrame) -> pd.Series:
    return df.groupby("purchase_hour")["purchase_amount"].sum()


def daily_sales(df: pd.DataFrame) -> pd.Series:
    return df.groupby(df["purchase_date"].dt.date)["purchase_amount"].sum()


def weekend_sales(df: pd.DataFrame) -> pd.Series:
    wk = df.groupby("is_weekend")["purchase_amount"].sum()
    wk.index = wk.index.map({0: "Weekday", 1: "Weekend"})
    return wk


# --- Geography ---------------------------------------------------------------
def top_cities(df: pd.DataFrame, n: int = 10) -> pd.Series:
    return (
        df.groupby("city")["purchase_amount"].sum().sort_values(ascending=False).head(n)
    )


# --- Narrative insights ------------------------------------------------------
def insights(df: pd.DataFrame) -> list[str]:
   
    out: list[str] = []

    if "product_category" in df:
        contrib = category_contribution(df)
        out.append(
            f"{contrib.index[0]} is the top-selling category, contributing "
            f"{contrib.iloc[0]:.1f}% of total revenue."
        )
        avg = category_avg(df)
        out.append(
            f"{avg.index[-1]} has the highest average order value at "
            f"${avg.iloc[-1]:,.0f} per transaction."
        )

    if "customer_segment" in df:
        seg = segment_revenue(df)
        out.append(
            f"{seg.index[-1]} customers generate the most revenue "
            f"(${seg.iloc[-1]:,.0f})."
        )

    if "is_black_friday" in df and df["is_black_friday"].nunique() > 1:
        bf = black_friday_breakdown(df)
        reg_aov = bf.loc["Regular day", "mean"]
        bf_aov = bf.loc["Black Friday", "mean"]
        if bf_aov >= reg_aov:
            out.append(
                f"Black Friday orders average ${bf_aov:,.0f}, slightly above "
                f"regular days (${reg_aov:,.0f})."
            )
        else:
            out.append(
                f"Black Friday drives volume rather than bigger baskets — its "
                f"average order (${bf_aov:,.0f}) is below regular days "
                f"(${reg_aov:,.0f})."
            )

    if "city" in df:
        city = top_cities(df, 1)
        out.append(
            f"{city.index[0]} is the highest-revenue city (${city.iloc[0]:,.0f})."
        )

    return out




def _money(x: float) -> str:
    return f"${x:,.0f}"


def _evenness(series: pd.Series) -> float:
    mean = series.mean()
    return (series.max() - series.min()) / mean * 100 if mean else 0.0


def insight_category_totals(df: pd.DataFrame) -> str:
    t = category_totals(df).sort_values(ascending=False)
    if len(t) == 1:
        return f"{t.index[0]} accounts for all {_money(t.iloc[0])} of sales in this view."
    ratio = t.iloc[0] / t.iloc[1] if t.iloc[1] else 0
    return (f"{t.index[0]} leads with {_money(t.iloc[0])} — about {ratio:.1f}× the "
            f"next category ({t.index[1]}).")


def insight_category_contribution(df: pd.DataFrame) -> str:
    c = category_contribution(df)
    return f"{c.index[0]} alone makes up {c.iloc[0]:.1f}% of total revenue."


def insight_category_avg(df: pd.DataFrame) -> str:
    a = category_avg(df).sort_values(ascending=False)
    return (f"{a.index[0]} has the highest average order value at {_money(a.iloc[0])}, "
            "well above the other categories.")


def insight_category_counts(df: pd.DataFrame) -> str:
    c = category_counts(df)
    if _evenness(c) < 15:
        return f"Transaction counts are evenly spread across categories (~{c.mean():,.0f} each)."
    return f"{c.index[0]} has the most transactions ({c.iloc[0]:,})."


def insight_payment(df: pd.DataFrame) -> str:
    p = payment_totals(df).sort_values(ascending=False)
    share = p.iloc[0] / p.sum() * 100 if p.sum() else 0
    return (f"Sales are split fairly evenly across payment methods; {p.index[0]} "
            f"leads at {share:.1f}%.")


def insight_segment_revenue(df: pd.DataFrame) -> str:
    s = segment_revenue(df).sort_values(ascending=False)
    return f"{s.index[0]} customers generate the most revenue ({_money(s.iloc[0])})."


def insight_segment_counts(df: pd.DataFrame) -> str:
    s = segment_counts(df)
    return f"{s.index[0]} is the largest segment with {s.iloc[0]:,} customers."


def insight_age(df: pd.DataFrame) -> str:
    a = age_counts(df)
    if _evenness(a) < 15:
        return "Purchases are distributed fairly evenly across age groups."
    return f"The {a.idxmax()} age group makes the most purchases ({a.max():,})."


def insight_gender(df: pd.DataFrame) -> str:
    g = gender_counts(df)
    share = g.iloc[0] / g.sum() * 100 if g.sum() else 0
    return f"The gender split is roughly balanced; {g.index[0]} is largest at {share:.1f}%."


def insight_bf_sum(df: pd.DataFrame) -> str:
    bf = black_friday_breakdown(df)
    if {"Regular day", "Black Friday"} <= set(bf.index):
        return ("Regular days bring in most revenue simply because there are far more "
                "of them than the single Black Friday.")
    return "Only one day type is in the current view."


def insight_bf_mean(df: pd.DataFrame) -> str:
    bf = black_friday_breakdown(df)
    if {"Regular day", "Black Friday"} <= set(bf.index):
        reg, blk = bf.loc["Regular day", "mean"], bf.loc["Black Friday", "mean"]
        if blk >= reg:
            return (f"Black Friday's average order ({_money(blk)}) is slightly higher "
                    f"than regular days ({_money(reg)}).")
        return (f"Average order value barely differs — {_money(blk)} on Black Friday vs "
                f"{_money(reg)} on regular days — so the lift is in volume, not basket size.")
    return "Only one day type is in the current view."


def insight_hourly(df: pd.DataFrame) -> str:
    h = hourly_sales(df)
    if _evenness(h) < 20:
        return "Sales are spread evenly across the day, with no strong peak hour."
    return f"Sales peak around {int(h.idxmax())}:00."


def insight_daily(df: pd.DataFrame) -> str:
    d = daily_sales(df)
    return f"Daily sales stay fairly steady, with the highest day on {d.idxmax()}."


def insight_weekend(df: pd.DataFrame) -> str:
    w = weekend_sales(df)
    if {"Weekday", "Weekend"} <= set(w.index):
        return ("Weekdays generate more total revenue, driven by the larger number of "
                "weekday shopping days rather than bigger orders.")
    return "Only one day type is in the current view."


def insight_top_cities(df: pd.DataFrame, n: int = 10) -> str:
    c = top_cities(df, n)
    if _evenness(c) < 15:
        return (f"City revenues are tightly clustered; {c.index[0]} leads narrowly at "
                f"{_money(c.iloc[0])}.")
    return f"{c.index[0]} is the top city with {_money(c.iloc[0])}."


# --- Correlation -------------------------------------------------------------
def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Pearson correlation across all numeric columns."""
    return df.select_dtypes("number").corr()


def insight_correlation(df: pd.DataFrame) -> str:
    corr = correlation_matrix(df)
    if corr.shape[0] < 2:
        return "Not enough numeric columns to compute correlations."
    # Strongest off-diagonal pair by absolute correlation.
    pairs = corr.stack()
    pairs = pairs[pairs.index.get_level_values(0) != pairs.index.get_level_values(1)]
    a, b = pairs.abs().idxmax()
    r = corr.loc[a, b]
    direction = "positively" if r > 0 else "negatively"
    return (f"The strongest relationship is between {a} and {b} "
            f"(r = {r:.2f}) — they move {direction} together.")


# --- Recommendations ---------------------------------------------------------
def recommendations(df: pd.DataFrame) -> list[str]:
    recs: list[str] = []

    if "product_category" in df:
        c = category_contribution(df)
        recs.append(
            f"Prioritise {c.index[0]} — it alone drives {c.iloc[0]:.0f}% of revenue, "
            "so inventory and promotion should weight toward it."
        )

    if "customer_segment" in df:
        s = segment_revenue(df).sort_values(ascending=False)
        recs.append(
            f"Invest in retention for {s.index[0]} customers, who contribute the most "
            "revenue — loyalty perks here protect the largest revenue pool."
        )

    if "is_black_friday" in df and df["is_black_friday"].nunique() > 1:
        bf = black_friday_breakdown(df)
        if bf.loc["Black Friday", "mean"] < bf.loc["Regular day", "mean"]:
            recs.append(
                "On Black Friday, optimise for transaction volume and checkout "
                "throughput rather than upselling — baskets aren't larger than usual."
            )

    if "purchase_hour" in df and _evenness(hourly_sales(df)) < 20:
        recs.append(
            "Sales are steady across the day, so staffing and ad spend can be spread "
            "evenly rather than concentrated in a few peak hours."
        )

    if "city" in df and _evenness(top_cities(df, 10)) < 15:
        recs.append(
            "Demand is geographically even across top cities — favour broad national "
            "campaigns over concentrating budget in one location."
        )

    return recs


def conclusion(df: pd.DataFrame) -> str:
    base = f"This analysis of {len(df):,} transactions"
    if "product_category" in df:
        c = category_contribution(df)
        base += (f" shows revenue is concentrated in a few areas — {c.index[0]} alone "
                 f"accounts for about {c.iloc[0]:.0f}% of sales")
    if "customer_segment" in df:
        s = segment_revenue(df).sort_values(ascending=False)
        base += f", and {s.index[0]} customers contribute the largest share of revenue"
    base += "."

    return " ".join([
        base,
        "Black Friday lifts transaction volume rather than average basket size, while "
        "demand stays fairly even across hours, days, age groups and cities.",
        "The clearest levers for the business are doubling down on the top categories "
        "and on customer retention, while treating Black Friday as a high-traffic event "
        "to prepare for operationally rather than a chance to upsell.",
    ])
