# Black Friday Sales Dashboard

Interactive Streamlit dashboard built from the `EDA_Project_1.ipynb` analysis.

## Run

A virtualenv with the dependencies is already set up in `.venv`:

```bash
cd ~/blackfriday_dashboard
.venv/bin/streamlit run app.py
```

Or with your own environment:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501.

## Data

Upload the sales CSV via the sidebar, or drop `retail_black_friday_sales..csv`
next to `app.py` and it loads automatically. Cleaning (mean-imputing prices,
mode-imputing `product_id`, dropping duplicates, parsing dates) matches the
notebook.

## Structure

- **`analysis.py`** — all data work: loading/cleaning the CSV, filtering, and the
  aggregation functions (category totals, segment revenue, hourly sales, etc.).
  Pure pandas, no Streamlit — import it from a notebook or unit-test it directly.
- **`app.py`** — the Streamlit UI only: sidebar, filters, KPI cards, and charts.
  It imports `analysis` and just renders what those functions return.

## Layout

- **KPIs** — total sales, transactions, average order value, Black Friday share.
- **Sidebar filters** — product category, customer segment, city, day type;
  every chart and KPI updates live.
- **Tabs** — Products (totals, contribution, averages, counts, payment split),
  Customers (segment revenue/counts, age, gender), Time & Black Friday (BF vs
  regular, hourly, daily trend, weekend), Geography (top-N cities), Data
  (summary stats + filterable table with CSV export).
