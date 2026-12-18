import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Accumulation Accounts (2008–2025)",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Accumulation Accounts Dashboard (2008–2025 Provisional)")

# Load and cache data for fast performance
@st.cache_data
def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    # Convert Values column from string/object to numeric safely
    df["Values_num"] = pd.to_numeric(df["Values"], errors="coerce")
    df["Period_str"] = df["Period"].astype(str)
    return df

CSV_FILE = "accumulation-accounts-2008-2025-provisional.csv"

try:
    df = load_data(CSV_FILE)
except FileNotFoundError:
    st.error(
        f"Could not find `{CSV_FILE}` in the current folder. "
        "Please place the CSV file in the same folder as `app.py`."
    )
    st.stop()

# Sidebar filters
st.sidebar.header("Filter Data")

sectors = sorted(df["Inst_sector"].dropna().unique())
selected_sector = st.sidebar.selectbox("Institutional Sector", sectors)

sector_df = df[df["Inst_sector"] == selected_sector]

descriptors = sorted(sector_df["Descriptor"].dropna().unique())
selected_descriptors = st.sidebar.multiselect(
    "Descriptor(s)",
    options=descriptors,
    default=descriptors[:1] if descriptors else [],
)

periods = sorted(df["Period"].dropna().unique())
selected_period_range = st.sidebar.select_slider(
    "Period Range",
    options=periods,
    value=(periods[0], periods[-1]),
)

# Apply filters
filtered_df = sector_df[
    (sector_df["Period"] >= selected_period_range[0])
    & (sector_df["Period"] <= selected_period_range[1])
]
if selected_descriptors:
    filtered_df = filtered_df[filtered_df["Descriptor"].isin(selected_descriptors)]

# KPI Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Rows", f"{len(filtered_df):,}")
col2.metric("Unique Periods", filtered_df["Period"].nunique())
col3.metric(
    "Average Value",
    f"{filtered_df['Values_num'].mean():,.2f}" if filtered_df["Values_num"].notna().any() else "N/A",
)
col4.metric(
    "Max Value",
    f"{filtered_df['Values_num'].max():,.2f}" if filtered_df["Values_num"].notna().any() else "N/A",
)

st.divider()

# Trend Chart
st.subheader(f"Trend Over Time — {selected_sector}")
if not filtered_df.empty and filtered_df["Values_num"].notna().any():
    chart_data = (
        filtered_df.pivot_table(
            index="Period_str",
            columns="Descriptor",
            values="Values_num",
            aggfunc="sum",
        )
        .sort_index()
    )
    st.line_chart(chart_data)
else:
    st.info("No numeric values available for the current filter selection.")

# Data Table & Download
st.subheader("Filtered Data Preview")
st.dataframe(
    filtered_df[
        ["Period", "Inst_sector", "Descriptor", "SNA08TRANS", "Asset_liability_code", "Values"]
    ],
    use_container_width=True,
)

csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered CSV",
    data=csv_bytes,
    file_name="filtered_accumulation_accounts.csv",
    mime="text/csv",
)

