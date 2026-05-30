import streamlit as st
import pandas as pd

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📊 Stock Market Dashboard (CSV Based)")
st.write("Historical stock analysis using uploaded dataset")

# -------------------------
# Load Dataset
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("stock_data.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    return df

df = load_data()

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("🔍 Filters")

start_date = st.sidebar.date_input(
    "Start Date",
    df["Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Date"].max().date()
)

filtered_df = df[
    (df["Date"] >= pd.to_datetime(start_date)) &
    (df["Date"] <= pd.to_datetime(end_date))
]

# -------------------------
# Metrics Section
# -------------------------
latest = filtered_df.iloc[-1]
previous = filtered_df.iloc[-2]

change_pct = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Close Price", f"${latest['Close']:.2f}")
c2.metric("High", f"${latest['High']:.2f}")
c3.metric("Low", f"${latest['Low']:.2f}")
c4.metric("Volume", f"{latest['Volume']:,}")
c5.metric("Daily Change", f"{change_pct:.2f}%")

# -------------------------
# Price Chart
# -------------------------
st.subheader("📉 Closing Price Trend")
st.line_chart(filtered_df.set_index("Date")["Close"])

# -------------------------
# Moving Averages
# -------------------------
st.subheader("📊 Moving Averages")

filtered_df["MA20"] = filtered_df["Close"].rolling(20).mean()
filtered_df["MA50"] = filtered_df["Close"].rolling(50).mean()

st.line_chart(
    filtered_df.set_index("Date")[["Close", "MA20", "MA50"]]
)

# -------------------------
# Volume Chart
# -------------------------
st.subheader("📦 Volume Analysis")
st.bar_chart(filtered_df.set_index("Date")["Volume"])



