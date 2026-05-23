import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# === Kaggle dataset config ===
KAGGLE_DATASET = "shivamb/netflix-shows"  # Change to any Kaggle dataset
# =============================

st.set_page_config(page_title='Data Analysis Dashboard', page_icon='📊', layout='wide')
# Dynamic title based on data source
# Dynamic title from dataset name
ds_name = KAGGLE_DATASET.split("/")[-1].replace("-", " ").title() if KAGGLE_DATASET else "Sample Data"
st.title(f"📊 {ds_name} Analysis")

def load_data(dataset=None):
    if dataset is None:
        dataset = KAGGLE_DATASET
    # Try Kaggle dataset first, fallback to generated data
    try:
        import kagglehub, os
        path = kagglehub.dataset_download(dataset)
        csv_file = [f for f in os.listdir(path) if f.endswith(".csv")][0]
        df = pd.read_csv(os.path.join(path, csv_file))
        return df
    except:
        # Fallback: generated sales data
        np.random.seed(42)
        dates = pd.date_range('2024-01-01', periods=200, freq='D')
        categories = ['电子产品', '服装', '食品', '家居']
        data = []
        for date in dates:
            for cat in categories:
                data.append({'日期': date, '品类': cat, '销售额': np.random.randint(500, 5000), '销量': np.random.randint(10, 100), '利润': np.random.randint(50, 1500)})
        return pd.DataFrame(data)

df = load_data(KAGGLE_DATASET)

# --- Auto-detect column types ---
num_cols = df.select_dtypes(include=["number"]).columns.tolist()
cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
date_cols = [c for c in df.columns if ("date" in c.lower() or "year" in c.lower()) and c not in num_cols]

st.sidebar.header("Filters")
# Category filter
filter_col = None
# Pick a good default category column (skip IDs and columns with too many unique values)
_good_cats = [c for c in cat_cols if df[c].nunique() < len(df) * 0.5 and df[c].nunique() > 1]
if _good_cats:
    default_idx = 0
    # Prefer meaningful columns
    for prefer in ['type', 'rating', 'country', 'category', 'region']:
        if prefer in _good_cats:
            default_idx = _good_cats.index(prefer)
            break
    filter_col = st.sidebar.selectbox("Category Column", _good_cats, index=default_idx)
    vals = sorted(df[filter_col].dropna().unique())
    selected = st.sidebar.multiselect(f"Select {filter_col}", options=vals, default=list(vals))
    if selected:
        df = df[df[filter_col].isin(selected)]

# Date filter
if date_cols:
    dc = date_cols[0]
    try:
        df[dc] = pd.to_datetime(df[dc], errors="coerce")
        min_d, max_d = df[dc].min(), df[dc].max()
        if pd.notna(min_d) and pd.notna(max_d):
            dr = st.sidebar.date_input("Date Range", value=(min_d.date(), max_d.date()))
            if isinstance(dr, tuple) and len(dr) == 2:
                df = df[(df[dc] >= pd.Timestamp(dr[0])) & (df[dc] <= pd.Timestamp(dr[1]))]
    except:
        pass

# --- Key Metrics ---
st.subheader("Key Metrics")
cols = st.columns(4)
cols[0].metric("Total Rows", f"{len(df):,}")
if num_cols:
    cols[1].metric(f"Avg {num_cols[0]}", f"{df[num_cols[0]].mean():,.1f}")
if len(num_cols) > 1:
    cols[2].metric(f"Sum {num_cols[1]}", f"{df[num_cols[1]].sum():,.0f}")
cols[3].metric("Columns", len(df.columns))

# --- Charts ---
st.subheader("Charts")
c1, c2 = st.columns(2)

with c1:
    if filter_col:
        st.markdown(f"**Count by {filter_col}**")
        count_data = df[filter_col].value_counts().head(10)
        st.bar_chart(count_data)
    elif _good_cats:
        st.markdown(f"**Count by {_good_cats[0]}**")
        st.bar_chart(df[_good_cats[0]].value_counts().head(10))

with c2:
    if len(num_cols) >= 2:
        st.markdown(f"**{num_cols[0]} vs {num_cols[1]}**")
        st.scatter_chart(df[[num_cols[0], num_cols[1]]].dropna().head(500))
    elif date_cols:
        dc = date_cols[0]
        st.markdown(f"**Trend by {dc}**")
        try:
            trend = df[dc].dropna()
            if pd.api.types.is_datetime64_any_dtype(trend):
                trend = trend.dt.year.value_counts().sort_index()
            else:
                trend = pd.to_datetime(trend, errors="coerce").dt.year.value_counts().sort_index()
            if not trend.empty:
                st.line_chart(trend)
            else:
                st.info("No trend data available")
        except Exception:
            st.info("Could not compute trend")
    elif num_cols:
        st.markdown(f"**Distribution of {num_cols[0]}**")
        st.bar_chart(df[num_cols[0]].value_counts(bins=20).sort_index())

# --- Data Table ---
st.subheader("Data Preview")
if st.checkbox("Show Raw Data", value=True):
    st.dataframe(df.head(100), use_container_width=True, height=300)

# --- Detail Analysis ---
if filter_col and num_cols:
    st.subheader(f"Detail: {filter_col} Breakdown")
    sel = st.selectbox(f"Select a {filter_col}", options=df[filter_col].dropna().unique()[:10])
    if sel:
        detail = df[df[filter_col] == sel]
        st.write(f"**{sel}**: {len(detail)} rows")
        st.dataframe(detail.describe(), use_container_width=True)

        if num_cols:
            fig, ax = plt.subplots(figsize=(7, 7))
            pie_data = df[filter_col].value_counts().head(8)
            wedges, texts, autotexts = ax.pie(
                pie_data.values,
                labels=pie_data.index,
                autopct="%1.1f%%",
                textprops={"fontsize": 11, "color": "black"},
                pctdistance=0.75,
                labeldistance=1.1,
            )
            for t in autotexts:
                t.set_fontsize(10)
                t.set_fontweight("bold")
            ax.set_title(f"Distribution by {filter_col}", fontsize=14, fontweight="bold")
            st.pyplot(fig)


