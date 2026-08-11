

import base64
from pathlib import Path

import plotly.express as px
import streamlit as st

import analysis as an

st.set_page_config(page_title="Black Friday Sales Dashboard", layout="wide")

# Wrap the pure loader with Streamlit's cache so re-runs don't re-read the CSV.
load_data = st.cache_data(show_spinner=False)(an.load_data)


def money(x: float) -> str:
    return f"${x:,.0f}"


def bar_chart(series, title, value_label, orientation="v"):
    fig = px.bar(series, orientation=orientation, title=title,
                 labels={"value": value_label})
    fig.update_layout(showlegend=False)
    return fig


def pie_chart(series, title, hole=0.0):
    return px.pie(names=series.index, values=series.values, title=title, hole=hole)
def render_insights(items):

    if not items:
        return
    bullets = "".join(f"<li>{item}</li>" for item in items)
    st.markdown(
        f"""
        <style>
        .insights-box {{
            background: linear-gradient(135deg, #1d3b2a 0%, #2f5d43 60%, #3a6b4d 100%);
            border-radius: 16px;
            padding: 22px 30px;
            margin: 6px 0 18px 0;
            color: #eef5ef;
        }}
        .insights-box .title {{ font-size: 1.1rem; font-weight: 600; margin-bottom: 14px; }}
        .insights-box ul {{ margin: 0; padding-left: 22px; }}
        .insights-box li {{ margin-bottom: 12px; line-height: 1.45; }}
        </style>
        <div class="insights-box">
            <div class="title">📌 Key Insights</div>
            <ul>{bullets}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_highlights(df):
  
    items = [
        f"{len(df):,} Transactions Analyzed",
        f"{df.shape[1]} Features Examined",
        "Product Category & Revenue Analysis",
        "Customer Demographic & Segment Analysis",
        "Payment Method Analysis",
        "Black Friday vs Regular Day Impact",
        "Hourly, Weekend & Daily Trends",
        "Top Cities by Revenue",
        "Interactive Streamlit Dashboard",
    ]
    rows = "".join(f"<div class='hl-item'>✅ {item}</div>" for item in items)
    st.markdown(
        f"""
        <style>
        .hl-box {{
            background: linear-gradient(135deg, #1d3b2a 0%, #2f5d43 60%, #3a6b4d 100%);
            border-radius: 16px; padding: 22px 30px; margin: 6px 0 18px 0; color: #eef5ef;
        }}
        .hl-box .title {{ font-size: 1.25rem; font-weight: 700; margin-bottom: 16px; }}
        .hl-item {{ margin-bottom: 11px; line-height: 1.4; }}
        </style>
        <div class="hl-box">
            <div class="title">✨ Project Highlights</div>
            {rows}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_conclusion(text):

    st.markdown(
        f"""
        <style>
        .conc-box {{
            background: linear-gradient(135deg, #23323a 0%, #2e4750 60%, #356068 100%);
            border-radius: 16px; padding: 22px 30px; margin: 6px 0 18px 0; color: #e9f1f2;
        }}
        .conc-box .title {{ font-size: 1.1rem; font-weight: 600; margin-bottom: 12px; }}
        .conc-box p {{ margin: 0; line-height: 1.6; }}
        </style>
        <div class="conc-box">
            <div class="title">📝 Conclusion</div>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_recommendations(items):
  
    if not items:
        return
    bullets = "".join(f"<li>{item}</li>" for item in items)
    st.markdown(
        f"""
        <style>
        .rec-box {{
            background: linear-gradient(135deg, #4a3a17 0%, #6b5320 60%, #806220 100%);
            border-radius: 16px; padding: 22px 30px; margin: 6px 0 18px 0; color: #f7f1e0;
        }}
        .rec-box .title {{ font-size: 1.1rem; font-weight: 600; margin-bottom: 14px; }}
        .rec-box ul {{ margin: 0; padding-left: 22px; }}
        .rec-box li {{ margin-bottom: 12px; line-height: 1.45; }}
        </style>
        <div class="rec-box">
            <div class="title">🎯 Recommendations</div>
            <ul>{bullets}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_about():
    """Blue 'About the Developer' profile card."""
    skills = ["Python", "SQL", "Power BI", "Statistics", "Data Visualization",
              "Business Analytics"]
    bullets = "".join(f"<li>{s}</li>" for s in skills)
    linkedin = "https://www.linkedin.com/in/rohith-nag-88733b328"
    github = "https://github.com/Rohithvarma118"
    phone = "8639711696"

    pfp_path = Path(__file__).parent / "assets" / "profile.jpg"
    pfp_html = ""
    if pfp_path.exists():
        b64 = base64.b64encode(pfp_path.read_bytes()).decode()
        pfp_html = f'<img class="pfp" src="data:image/jpeg;base64,{b64}"/>'

    st.markdown(
        f"""
        <style>
        .about-box {{
            background: linear-gradient(135deg, #1b2f4a 0%, #243b5e 60%, #2c4a73 100%);
            border-radius: 16px; padding: 26px 32px; margin: 6px 0 18px 0; color: #e8eef7;
        }}
        .about-box .pfp {{
            width: 130px; height: 130px; border-radius: 50%; object-fit: cover;
            object-position: center 38%; border: 3px solid #8ec5ff; margin-bottom: 18px;
        }}
        .about-box .hi {{ font-size: 1.25rem; margin-bottom: 14px; }}
        .about-box .bio {{ margin-bottom: 18px; line-height: 1.55; opacity: 0.95; }}
        .about-box .lead {{ margin-bottom: 12px; }}
        .about-box ul {{ margin: 0 0 18px 0; padding-left: 22px; }}
        .about-box li {{ margin-bottom: 10px; line-height: 1.4; }}
        .about-box .contact-title {{ font-weight: 600; margin-bottom: 10px; }}
        .about-box .contact {{ margin-bottom: 9px; line-height: 1.4; }}
        .about-box a {{ color: #8ec5ff; text-decoration: none; }}
        .about-box a:hover {{ text-decoration: underline; }}
        </style>
        <div class="about-box">
            {pfp_html}
            <div class="hi">👋 Hi, I'm <b>Bodakuntla Rohith Nag</b></div>
            <div class="bio">
                I'm an aspiring data analyst who loves turning raw numbers into
                clear, actionable stories. This dashboard is one of my projects — an
                end-to-end analysis of Black Friday retail sales, covering everything
                from cleaning 100,000 transactions to building interactive
                visualizations and drawing out business insights. I'm always learning
                and keen to grow my skills in data and analytics.
            </div>
            <div class="lead">Aspiring Data Analyst passionate about:</div>
            <ul>{bullets}</ul>
            <div class="contact-title">📬 Connect with me</div>
            <div class="contact">💼 LinkedIn: <a href="{linkedin}" target="_blank">{linkedin}</a></div>
            <div class="contact">🐙 GitHub: <a href="{github}" target="_blank">{github}</a></div>
            <div class="contact">📞 Phone: <a href="tel:{phone}">{phone}</a></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_pages(pages):
    """Blue 'Dashboard Pages' guide card listing the tabs and what they hold."""
    rows = "".join(
        f"<div class='pg-item'>{emoji} <b>{name}</b> — {desc}</div>"
        for emoji, name, desc in pages
    )
    st.markdown(
        f"""
        <style>
        .pg-box {{
            background: linear-gradient(135deg, #1b2f4a 0%, #243b5e 60%, #2c4a73 100%);
            border-radius: 16px; padding: 22px 30px; margin: 6px 0 18px 0; color: #e8eef7;
        }}
        .pg-box .title {{ font-size: 1.25rem; font-weight: 700; margin-bottom: 8px; }}
        .pg-box .sub {{ opacity: 0.85; margin-bottom: 14px; }}
        .pg-item {{ margin-bottom: 11px; line-height: 1.4; }}
        </style>
        <div class="pg-box">
            <div class="title">🧭 Dashboard Pages</div>
            <div class="sub">Use the tabs above to explore:</div>
            {rows}
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- Data source -------------------------------------------------------------
st.sidebar.header("Data")
uploaded = st.sidebar.file_uploader("Upload sales CSV", type="csv")

if uploaded is not None:
    df = load_data(uploaded)
elif Path(an.DEFAULT_CSV).exists():
    df = load_data(an.DEFAULT_CSV)
else:
    st.title("🛒 Black Friday Sales Dashboard")
    st.info(
        f"Upload the sales CSV in the sidebar, or place **{an.DEFAULT_CSV}** "
        "next to `app.py`."
    )
    st.stop()

# --- Filters -----------------------------------------------------------------
st.sidebar.header("Filters")


def multiselect_filter(label: str, col: str):
    if col not in df:
        return None
    options = sorted(df[col].dropna().unique().tolist())
    return st.sidebar.multiselect(label, options, default=options)


cat_sel = multiselect_filter("Product category", "product_category")
seg_sel = multiselect_filter("Customer segment", "customer_segment")
city_sel = multiselect_filter("City", "city")
day_choice = st.sidebar.radio(
    "Day type", ["All", "Black Friday only", "Regular days only"], index=0
)

fdf = an.apply_filters(df, cat_sel, seg_sel, city_sel, day_choice)

st.title("🛒 Black Friday Retail Sales Dashboard")
if fdf.empty:
    st.warning("No rows match the current filters.")
    st.stop()

# --- KPI row -----------------------------------------------------------------
m = an.kpis(fdf)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total sales", money(m["total_sales"]))
k2.metric("Transactions", f"{m['transactions']:,}")
k3.metric("Avg order value", money(m["avg_order"]))
k4.metric("Black Friday share", f"{m['bf_share']:.1f}%")

st.divider()

# --- Tabs --------------------------------------------------------------------
(tab_overview, tab_products, tab_customers, tab_time, tab_geo, tab_corr,
 tab_data, tab_insights, tab_about) = st.tabs(
    ["Overview", "Products", "Customers", "Time & Black Friday", "Geography",
     "Correlation", "Data", "Key Insights", "About Developer"]
)

DASHBOARD_PAGES = [
    ("🛍️", "Products", "category sales, revenue contribution, payment methods"),
    ("👥", "Customers", "segment revenue, age groups, gender split"),
    ("🕒", "Time & Black Friday", "Black Friday impact, hourly, daily & weekend trends"),
    ("📍", "Geography", "top cities by revenue"),
    ("🌡️", "Correlation", "heatmap of relationships between numeric features"),
    ("📋", "Data", "summary statistics and the filterable raw table"),
    ("📌", "Key Insights", "headline findings, recommendations and conclusion"),
    ("🧑‍💻", "About Developer", "about the person behind this analysis"),
]

with tab_overview:
    render_highlights(df)

    st.subheader("📄 Dataset preview")
    st.caption(f"{len(df):,} rows × {df.shape[1]} columns")
    st.dataframe(df.head(10), width="stretch")

    render_pages(DASHBOARD_PAGES)


def chart(target, fig):
    """Render a chart in the given column/container."""
    target.plotly_chart(fig, width="stretch")


with tab_products:
    c1, c2 = st.columns(2)
    chart(c1, bar_chart(an.category_totals(fdf), "Total sales by product category",
                        "Total sales", orientation="h"))
    chart(c2, pie_chart(an.category_contribution(fdf),
                        "Revenue contribution by category (%)", hole=0.4))

    c3, c4 = st.columns(2)
    chart(c3, bar_chart(an.category_avg(fdf), "Average order value by category",
                        "Avg sales", orientation="h"))
    chart(c4, bar_chart(an.category_counts(fdf), "Transaction count by category", "Count"))

    notes = [
        an.insight_category_totals(fdf),
        an.insight_category_contribution(fdf),
        an.insight_category_avg(fdf),
        an.insight_category_counts(fdf),
    ]
    if "payment_method" in fdf:
        chart(st, pie_chart(an.payment_totals(fdf), "Sales share by payment method"))
        notes.append(an.insight_payment(fdf))
    render_insights(notes)

with tab_customers:
    notes = []
    c1, c2 = st.columns(2)
    if "customer_segment" in fdf:
        chart(c1, bar_chart(an.segment_revenue(fdf), "Revenue by customer segment",
                            "Total sales", orientation="h"))
        chart(c2, bar_chart(an.segment_counts(fdf), "Customer count by segment", "Count"))
        notes += [an.insight_segment_revenue(fdf), an.insight_segment_counts(fdf)]

    c3, c4 = st.columns(2)
    if "age_group" in fdf:
        chart(c3, bar_chart(an.age_counts(fdf), "Transactions by age group", "Count"))
        notes.append(an.insight_age(fdf))
    if "gender" in fdf:
        chart(c4, pie_chart(an.gender_counts(fdf), "Gender distribution"))
        notes.append(an.insight_gender(fdf))
    render_insights(notes)

with tab_time:
    notes = []
    if "is_black_friday" in fdf:
        bf = an.black_friday_breakdown(fdf)
        c1, c2 = st.columns(2)
        chart(c1, bar_chart(bf["sum"], "Total sales: Black Friday vs regular", "Total sales"))
        chart(c2, bar_chart(bf["mean"], "Avg order value: Black Friday vs regular", "Avg sales"))
        notes += [an.insight_bf_sum(fdf), an.insight_bf_mean(fdf)]

    if "purchase_hour" in fdf:
        fig = px.line(an.hourly_sales(fdf), markers=True, title="Sales by hour of day",
                      labels={"value": "Total sales", "purchase_hour": "Hour"})
        fig.update_layout(showlegend=False)
        chart(st, fig)
        notes.append(an.insight_hourly(fdf))

    if "purchase_date" in fdf and fdf["purchase_date"].notna().any():
        fig = px.line(an.daily_sales(fdf), markers=True, title="Daily sales trend",
                      labels={"value": "Total sales", "index": "Date"})
        fig.update_layout(showlegend=False)
        chart(st, fig)
        notes.append(an.insight_daily(fdf))

    if "is_weekend" in fdf:
        chart(st, bar_chart(an.weekend_sales(fdf), "Weekday vs weekend sales", "Total sales"))
        notes.append(an.insight_weekend(fdf))
    render_insights(notes)

with tab_geo:
    if "city" in fdf:
        top_n = st.slider("Top N cities", 5, 20, 10)
        cities = an.top_cities(fdf, top_n).sort_values()
        chart(st, bar_chart(cities, f"Top {top_n} cities by sales", "Total sales",
                            orientation="h"))
        render_insights([an.insight_top_cities(fdf, top_n)])

with tab_corr:
    corr = an.correlation_matrix(fdf)
    if corr.shape[0] < 2:
        st.info("Not enough numeric columns to compute correlations.")
    else:
        fig = px.imshow(
            corr, text_auto=".2f", aspect="auto",
            color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
            title="Correlation between numeric features",
        )
        chart(st, fig)
        st.caption(
            "Pearson correlation: +1 = move together, −1 = move oppositely, "
            "0 = no linear relationship."
        )
        render_insights([an.insight_correlation(fdf)])

with tab_insights:
    st.subheader("Headline findings")
    render_insights(an.insights(fdf))
    st.subheader("What to do about it")
    render_recommendations(an.recommendations(fdf))
    st.subheader("Conclusion")
    render_conclusion(an.conclusion(fdf))

with tab_data:
    st.subheader("Summary statistics")
    st.dataframe(fdf.describe(include="number"), width="stretch")
    st.subheader("Filtered data")
    st.dataframe(fdf.head(200), width="stretch")
    st.download_button(
        "Download filtered data (CSV)",
        fdf.to_csv(index=False).encode(),
        file_name="filtered_sales.csv",
        mime="text/csv",
    )

with tab_about:
    st.header("🧑‍💻 About Developer")
    render_about()
