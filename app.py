# # # import streamlit as st
# # # import pandas as pd
# # # import plotly.graph_objects as go

# # # # ---------------------------
# # # # Page Config
# # # # ---------------------------
# # # st.set_page_config(page_title="Stock Market Dashboard", layout="wide")

# # # st.title("📈 APPLE Stock Market  Dashboard")

# # # # ---------------------------
# # # # Load Data
# # # # ---------------------------
# # # df = pd.read_csv("AAPL.csv")
# # # df['Date'] = pd.to_datetime(df['Date'])
# # # df = df.sort_values("Date")

# # # import streamlit as st
# # # import pandas as pd
# # # import plotly.graph_objects as go

# # # # -------------------------
# # # # Page Config
# # # # -------------------------
# # # st.set_page_config(
# # #     page_title="Apple Stock Dashboard",
# # #     page_icon="🍎",
# # #     layout="wide"
# # # )

# # # # -------------------------
# # # # DARK THEME (CSS)
# # # # -------------------------
# # # st.markdown(
# # #     """
# # #     <style>
# # #     .stApp {
# # #         background-color: #0e1117;
# # #         color: #fafafa;
# # #     }
# # #     [data-testid="stSidebar"] {
# # #         background-color: #1c1f26;
# # #     }
# # #     div[data-testid="metric-container"] {
# # #         background-color: #1c1f26;
# # #         border: 1px solid #2a2e39;
# # #         padding: 15px;
# # #         border-radius: 10px;
# # #     }
# # #     </style>
# # #     """,
# # #     unsafe_allow_html=True
# # # )

# # # # -------------------------
# # # # Title
# # # # -------------------------
# # # st.title(" Apple (AAPL) Stock Market Dashboard")
# # # st.caption("Dark theme • Historical analysis using CSV data")

# # # # -------------------------
# # # # Load Data
# # # # -------------------------
# # # @st.cache_data
# # # def load_data():
# # #     df = pd.read_csv("AAPL.csv")
# # #     df["Date"] = pd.to_datetime(df["Date"])
# # #     df = df.sort_values("Date")
# # #     return df

# # # df = load_data()

# # # # -------------------------
# # # # Sidebar Filters
# # # # -------------------------
# # # st.sidebar.header("📅 Date Filter")

# # # start_date = st.sidebar.date_input(
# # #     "Start Date", df["Date"].min().date()
# # # )

# # # end_date = st.sidebar.date_input(
# # #     "End Date", df["Date"].max().date()
# # # )

# # # df = df[
# # #     (df["Date"] >= pd.to_datetime(start_date)) &
# # #     (df["Date"] <= pd.to_datetime(end_date))
# # # ]

# # # # -------------------------
# # # # Metrics
# # # # -------------------------
# # # latest = df.iloc[-1]
# # # previous = df.iloc[-2]

# # # change_pct = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100

# # # c1, c2, c3, c4, c5 = st.columns(5)

# # # c1.metric("Close", f"${latest['Close']:.2f}")
# # # c2.metric("High", f"${latest['High']:.2f}")
# # # c3.metric("Low", f"${latest['Low']:.2f}")
# # # c4.metric("Volume", f"{latest['Volume']:,}")
# # # c5.metric("Daily Change", f"{change_pct:.2f}%")

# # # # -------------------------
# # # # Candlestick Chart
# # # # -------------------------
# # # st.subheader("📈 Apple Price Movement")

# # # fig = go.Figure(data=[
# # #     go.Candlestick(
# # #         x=df["Date"],
# # #         open=df["Open"],
# # #         high=df["High"],
# # #         low=df["Low"],
# # #         close=df["Close"],
# # #         increasing_line_color="#00ff9c",
# # #         decreasing_line_color="#ff4b4b",
# # #     )
# # # ])

# # # fig.update_layout(
# # #     template="plotly_dark",
# # #     height=600,
# # #     xaxis_title="Date",
# # #     yaxis_title="Price ($)"
# # # )

# # # st.plotly_chart(fig, use_container_width=True)

# # # # -------------------------
# # # # Moving Averages
# # # # -------------------------
# # # st.subheader("📉 Moving Averages")

# # # df["MA20"] = df["Close"].rolling(20).mean()
# # # df["MA50"] = df["Close"].rolling(50).mean()

# # # ma_fig = go.Figure()
# # # ma_fig.add_trace(go.Scatter(
# # #     x=df["Date"], y=df["Close"], name="Close"
# # # ))
# # # ma_fig.add_trace(go.Scatter(
# # #     x=df["Date"], y=df["MA20"], name="MA 20"
# # # ))
# # # ma_fig.add_trace(go.Scatter(
# # #     x=df["Date"], y=df["MA50"], name="MA 50"
# # # ))

# # # ma_fig.update_layout(template="plotly_dark", height=450)
# # # st.plotly_chart(ma_fig, use_container_width=True)

# # # # -------------------------
# # # # Volume Chart
# # # # -------------------------
# # # st.subheader("📊 Volume Analysis")
# # # st.bar_chart(df.set_index("Date")["Volume"])

# # # # ---------------------------
# # # # Sidebar Filters
# # # # ---------------------------
# # # st.sidebar.header("🔍 Filters")

# # # start_date = st.sidebar.date_input(
# # #     "Start Date", df['Date'].min().date()
# # # )

# # # end_date = st.sidebar.date_input(
# # #     "End Date", df['Date'].max().date()
# # # )

# # # filtered_df = df[
# # #     (df['Date'] >= pd.to_datetime(start_date)) &
# # #     (df['Date'] <= pd.to_datetime(end_date))
# # # ]

# # # # ---------------------------
# # # # Summary Metrics
# # # # ---------------------------
# # # latest = filtered_df.iloc[-1]
# # # previous = filtered_df.iloc[-2]

# # # change_pct = ((latest['Close'] - previous['Close']) / previous['Close']) * 100

# # # col1, col2, col3, col4, col5 = st.columns(5)

# # # col1.metric("Close Price", f"${latest['Close']:.2f}")
# # # col2.metric("High", f"${latest['High']:.2f}")
# # # col3.metric("Low", f"${latest['Low']:.2f}")
# # # col4.metric("Volume", f"{latest['Volume']:,}")
# # # col5.metric("Change %", f"{change_pct:.2f}%")

# # # # ---------------------------
# # # # Candlestick Chart
# # # # ---------------------------
# # # fig = go.Figure(data=[
# # #     go.Candlestick(
# # #         x=filtered_df['Date'],
# # #         open=filtered_df['Open'],
# # #         high=filtered_df['High'],
# # #         low=filtered_df['Low'],
# # #         close=filtered_df['Close']
# # #     )
# # # ])

# # # fig.update_layout(
# # #     title="Stock Price Movement",
# # #     xaxis_title="Date",
# # #     yaxis_title="Price",
# # #     height=600
# # # )

# # # st.plotly_chart(fig, use_container_width=True)

# # # # ---------------------------
# # # # Moving Averages
# # # # ---------------------------
# # # st.subheader("📉 Moving Averages")

# # # filtered_df['MA20'] = filtered_df['Close'].rolling(20).mean()
# # # filtered_df['MA50'] = filtered_df['Close'].rolling(50).mean()

# # # ma_fig = go.Figure()
# # # ma_fig.add_trace(go.Scatter(
# # #     x=filtered_df['Date'], y=filtered_df['Close'],
# # #     name="Close Price"
# # # ))
# # # ma_fig.add_trace(go.Scatter(
# # #     x=filtered_df['Date'], y=filtered_df['MA20'],
# # #     name="MA 20"
# # # ))
# # # ma_fig.add_trace(go.Scatter(
# # #     x=filtered_df['Date'], y=filtered_df['MA50'],
# # #     name="MA 50"
# # # ))

# # # ma_fig.update_layout(height=500)
# # # st.plotly_chart(ma_fig, use_container_width=True)

# # # # ---------------------------
# # # # Volume Chart
# # # # ---------------------------
# # # st.subheader("📊 Volume Analysis")

# # # st.bar_chart(filtered_df.set_index("Date")['Volume'])

# # import streamlit as st
# # import pandas as pd
# # import plotly.graph_objects as go

# # # -------------------------
# # # Page Config (ONLY ONCE)
# # # -------------------------
# # st.set_page_config(
# #     page_title="Apple Stock Dashboard",
# #     page_icon="🍎",
# #     layout="wide"
# # )

# # # -------------------------
# # # Dark Theme CSS
# # # -------------------------
# # st.markdown("""
# # <style>
# # .stApp {background-color: #0e1117; color: #fafafa;}
# # [data-testid="stSidebar"] {background-color: #1c1f26;}
# # div[data-testid="metric-container"] {
# #     background-color: #1c1f26;
# #     border: 1px solid #2a2e39;
# #     padding: 15px;
# #     border-radius: 10px;
# # }
# # </style>
# # """, unsafe_allow_html=True)

# # st.title("🍎 Apple (AAPL) Stock Dashboard")

# # # -------------------------
# # # Load Data
# # # -------------------------
# # @st.cache_data
# # def load_data():
# #     df = pd.read_csv("AAPL.csv")
# #     df["Date"] = pd.to_datetime(df["Date"])
# #     df = df.sort_values("Date")
# #     return df

# # df = load_data()

# # # -------------------------
# # # Sidebar Filter (ONLY ONCE)
# # # -------------------------
# # st.sidebar.header("📅 Date Filter")

# # start_date = st.sidebar.date_input(
# #     "Start Date",
# #     value=df["Date"].min().date(),
# #     key="start_date"
# # )

# # end_date = st.sidebar.date_input(
# #     "End Date",
# #     value=df["Date"].max().date(),
# #     key="end_date"
# # )

# # filtered_df = df[
# #     (df["Date"] >= pd.to_datetime(start_date)) &
# #     (df["Date"] <= pd.to_datetime(end_date))
# # ]

# # # -------------------------
# # # Metrics
# # # -------------------------
# # latest = filtered_df.iloc[-1]
# # previous = filtered_df.iloc[-2]

# # change_pct = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100

# # c1, c2, c3, c4, c5 = st.columns(5)

# # c1.metric("Close", f"${latest['Close']:.2f}")
# # c2.metric("High", f"${latest['High']:.2f}")
# # c3.metric("Low", f"${latest['Low']:.2f}")
# # c4.metric("Volume", f"{latest['Volume']:,}")
# # c5.metric("Daily Change", f"{change_pct:.2f}%")

# # # -------------------------
# # # Candlestick Chart
# # # -------------------------
# # st.subheader("📈 Price Movement")

# # fig = go.Figure(data=[go.Candlestick(
# #     x=filtered_df["Date"],
# #     open=filtered_df["Open"],
# #     high=filtered_df["High"],
# #     low=filtered_df["Low"],
# #     close=filtered_df["Close"],
# #     increasing_line_color="#00ff9c",
# #     decreasing_line_color="#ff4b4b"
# # )])

# # fig.update_layout(template="plotly_dark", height=600)
# # st.plotly_chart(fig, width="stretch")

# # # -------------------------
# # # Moving Averages
# # # -------------------------
# # st.subheader("📉 Moving Averages")

# # filtered_df["MA20"] = filtered_df["Close"].rolling(20).mean()
# # filtered_df["MA50"] = filtered_df["Close"].rolling(50).mean()

# # ma_fig = go.Figure()
# # ma_fig.add_trace(go.Scatter(x=filtered_df["Date"], y=filtered_df["Close"], name="Close"))
# # ma_fig.add_trace(go.Scatter(x=filtered_df["Date"], y=filtered_df["MA20"], name="MA 20"))
# # ma_fig.add_trace(go.Scatter(x=filtered_df["Date"], y=filtered_df["MA50"], name="MA 50"))

# # ma_fig.update_layout(template="plotly_dark", height=450)
# # st.plotly_chart(ma_fig, width="stretch")

# # # -------------------------
# # # Volume Chart
# # # -------------------------
# # st.subheader("📊 Volume Analysis")
# # st.bar_chart(filtered_df.set_index("Date")["Volume"])


# import streamlit as st
# import pandas as pd
# import plotly.graph_objects as go
# import plotly.express as px
# from plotly.subplots import make_subplots
# import os

# # -------------------------
# # Page Config
# # -------------------------
# st.set_page_config(
#     page_title="Stock Market Dashboard",
#     page_icon="📈",
#     layout="wide"
# )

# # -------------------------
# # Dark Theme CSS
# # -------------------------
# st.markdown("""
# <style>
# .stApp {background-color: #0e1117; color: #ffffff;}
# [data-testid="stSidebar"] {background-color: #1c1f26; color: #ffffff;}
# div[data-testid="metric-container"] {
#     background-color: #1c1f26;
#     border: 1px solid #2a2e39;
#     padding: 15px;
#     border-radius: 10px;
#     color: #ffffff;
# }
# .stSubheader, .stCaption, .stMarkdown {color: #ffffff;}
# </style>
# """, unsafe_allow_html=True)

# st.title("📈 Stock Market Dashboard")
# st.caption("Compare and analyze stock performance • Data from Kaggle (e.g., AAPL.csv, NFLX.csv)")

# # -------------------------
# # Load and Merge Data
# # -------------------------
# @st.cache_data
# def load_and_merge_data():
#     data_dir = "."  # Changed to current directory (no need for 'data/' folder)
#     dfs = []
#     for file in os.listdir(data_dir):
#         if file.endswith(".csv"):
#             df = pd.read_csv(os.path.join(data_dir, file))
#             df["Date"] = pd.to_datetime(df["Date"])
#             df["Source"] = file.replace(".csv", "")  # e.g., AAPL, NFLX
#             dfs.append(df)
#     merged_df = pd.concat(dfs, ignore_index=True)
#     merged_df = merged_df.sort_values(["Source", "Date"])
#     return merged_df

# df = load_and_merge_data()

# # -------------------------
# # Sidebar Filters
# # -------------------------
# st.sidebar.header("🔍 Filters")

# available_stocks = df["Source"].unique()
# selected_stocks = st.sidebar.multiselect(
#     "Select Stocks to Compare",
#     options=available_stocks,
#     default=available_stocks[:2] if len(available_stocks) >= 2 else available_stocks
# )

# start_date = st.sidebar.date_input(
#     "Start Date",
#     value=df["Date"].min().date()
# )

# end_date = st.sidebar.date_input(
#     "End Date",
#     value=df["Date"].max().date()
# )

# filtered_df = df[
#     (df["Source"].isin(selected_stocks)) &
#     (df["Date"] >= pd.to_datetime(start_date)) &
#     (df["Date"] <= pd.to_datetime(end_date))
# ]

# # -------------------------
# # Metrics for Selected Stocks
# # -------------------------
# st.subheader("📊 Key Metrics")
# cols = st.columns(len(selected_stocks))
# for i, stock in enumerate(selected_stocks):
#     stock_df = filtered_df[filtered_df["Source"] == stock]
#     if not stock_df.empty:
#         latest = stock_df.iloc[-1]
#         previous = stock_df.iloc[-2] if len(stock_df) > 1 else latest
#         change_pct = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100 if previous["Close"] != 0 else 0
#         cols[i].metric(
#             f"{stock} Close",
#             f"${latest['Close']:.2f}",
#             f"{change_pct:.2f}%"
#         )

# # -------------------------
# # Comparative Price Chart
# # -------------------------
# st.subheader("📈 Comparative Price Movement")
# price_fig = go.Figure()
# for stock in selected_stocks:
#     stock_df = filtered_df[filtered_df["Source"] == stock]
#     price_fig.add_trace(go.Scatter(
#         x=stock_df["Date"],
#         y=stock_df["Close"],
#         mode="lines",
#         name=stock
#     ))
# price_fig.update_layout(
#     template="plotly_dark",
#     height=500,
#     xaxis_title="Date",
#     yaxis_title="Close Price ($)"
# )
# st.plotly_chart(price_fig, use_container_width=True)

# # -------------------------
# # Candlestick Chart (for first selected stock)
# # -------------------------
# if selected_stocks:
#     primary_stock = selected_stocks[0]
#     st.subheader(f"📊 {primary_stock} Candlestick Chart")
#     stock_df = filtered_df[filtered_df["Source"] == primary_stock]
#     fig = go.Figure(data=[go.Candlestick(
#         x=stock_df["Date"],
#         open=stock_df["Open"],
#         high=stock_df["High"],
#         low=stock_df["Low"],
#         close=stock_df["Close"],
#         increasing_line_color="#00ff9c",
#         decreasing_line_color="#ff4b4b"
#     )])
#     fig.update_layout(
#         template="plotly_dark",
#         height=500,
#         xaxis_title="Date",
#         yaxis_title="Price ($)"
#     )
#     st.plotly_chart(fig, use_container_width=True)

# # -------------------------
# # Moving Averages Comparison
# # -------------------------
# st.subheader("📉 Moving Averages Comparison")
# ma_fig = go.Figure()
# for stock in selected_stocks:
#     stock_df = filtered_df[filtered_df["Source"] == stock].copy()
#     stock_df["MA20"] = stock_df["Close"].rolling(20).mean()
#     stock_df["MA50"] = stock_df["Close"].rolling(50).mean()
#     ma_fig.add_trace(go.Scatter(
#         x=stock_df["Date"],
#         y=stock_df["MA20"],
#         name=f"{stock} MA20",
#         line=dict(dash="dash")
#     ))
#     ma_fig.add_trace(go.Scatter(
#         x=stock_df["Date"],
#         y=stock_df["MA50"],
#         name=f"{stock} MA50",
#         line=dict(dash="dot")
#     ))
# ma_fig.update_layout(
#     template="plotly_dark",
#     height=500,
#     xaxis_title="Date",
#     yaxis_title="Price ($)"
# )
# st.plotly_chart(ma_fig, use_container_width=True)

# # -------------------------
# # Volume Comparison
# # -------------------------
# st.subheader("📊 Volume Comparison")
# vol_fig = go.Figure()
# for stock in selected_stocks:
#     stock_df = filtered_df[filtered_df["Source"] == stock]
#     vol_fig.add_trace(go.Bar(
#         x=stock_df["Date"],
#         y=stock_df["Volume"],
#         name=stock
#     ))
# vol_fig.update_layout(
#     template="plotly_dark",
#     height=500,
#     xaxis_title="Date",
#     yaxis_title="Volume"
# )
# st.plotly_chart(vol_fig, use_container_width=True)

# # -------------------------
# # Correlation Heatmap
# # -------------------------
# st.subheader("🔗 Stock Correlation")
# if len(selected_stocks) > 1:
#     pivot_df = filtered_df.pivot(index="Date", columns="Source", values="Close")
#     corr = pivot_df.corr()
#     heatmap = px.imshow(
#         corr,
#         text_auto=True,
#         title="Correlation Matrix",
#         template="plotly_dark"
#     )
#     st.plotly_chart(heatmap, use_container_width=True)
# else:
#     st.write("Select at least two stocks to view correlation.")

# #new
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📈",
    layout="wide"
)

# -------------------------
# Dark Theme CSS (Enhanced for White Text)
# -------------------------
st.markdown("""
<style>
.stApp {background-color: #0e1117; color: #ffffff;}
[data-testid="stSidebar"] {background-color: #1c1f26; color: #ffffff;}
div[data-testid="metric-container"] {
    background-color: #1c1f26;
    border: 1px solid #2a2e39;
    padding: 15px;
    border-radius: 10px;
    color: #ffffff;
}
.stSubheader, .stCaption, .stMarkdown, .stMetricLabel, .stMetricValue, .stTextInput, .stNumberInput, .stSelectbox, .stMultiselect {color: #ffffff;}
.stSidebar .stMarkdown, .stSidebar .stSubheader {color: #ffffff;}
</style>
""", unsafe_allow_html=True)

st.title("📈 Stock Market Dashboard")
st.caption("Compare and analyze stock performance • Data from Kaggle (e.g., AAPL.csv, NFLX.csv)")

# -------------------------
# Load and Merge Data
# -------------------------
@st.cache_data
def load_and_merge_data():
    data_dir = "."  # Current directory for CSV files
    dfs = []
    for file in os.listdir(data_dir):
        if file.endswith(".csv"):
            df = pd.read_csv(os.path.join(data_dir, file))
            df["Date"] = pd.to_datetime(df["Date"])
            df["Source"] = file.replace(".csv", "")  # e.g., AAPL, NFLX
            dfs.append(df)
    merged_df = pd.concat(dfs, ignore_index=True)
    merged_df = merged_df.sort_values(["Source", "Date"])
    return merged_df

df = load_and_merge_data()

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("🔍 Filters")

available_stocks = df["Source"].unique()
selected_stocks = st.sidebar.multiselect(
    "Select Stocks to Compare",
    options=available_stocks,
    default=available_stocks[:2] if len(available_stocks) >= 2 else available_stocks
)

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Date"].max().date()
)

# New Feature: Minimum Close Price Filter
min_close_price = st.sidebar.number_input(
    "Minimum Close Price ($)",
    min_value=0.0,
    value=0.0,  # Default to 0 (no filter)
    step=0.01,
    help="Filter data to show only rows where Close price is at or above this value (e.g., 131.56 for AAPL)."
)

filtered_df = df[
    (df["Source"].isin(selected_stocks)) &
    (df["Date"] >= pd.to_datetime(start_date)) &
    (df["Date"] <= pd.to_datetime(end_date)) &
    (df["Close"] >= min_close_price)  # Apply price filter
]

# -------------------------
# Metrics for Selected Stocks
# -------------------------
st.subheader("📊 Key Metrics")
cols = st.columns(len(selected_stocks))
for i, stock in enumerate(selected_stocks):
    stock_df = filtered_df[filtered_df["Source"] == stock]
    if not stock_df.empty:
        latest = stock_df.iloc[-1]
        previous = stock_df.iloc[-2] if len(stock_df) > 1 else latest
        change_pct = ((latest["Close"] - previous["Close"]) / previous["Close"]) * 100 if previous["Close"] != 0 else 0
        cols[i].metric(
            f"{stock} Close",
            f"${latest['Close']:.2f}",
            f"{change_pct:.2f}%"
        )

# -------------------------
# NEW: Insight Data Cards (Separate Cards with Insights)
# -------------------------
st.subheader("📋 Stock Insights (Data Cards)")
insight_cols = st.columns(len(selected_stocks))
for i, stock in enumerate(selected_stocks):
    stock_df = filtered_df[filtered_df["Source"] == stock]
    if not stock_df.empty:
        avg_close = stock_df["Close"].mean()
        volatility = stock_df["Close"].std()
        recent_trend = "Bullish" if stock_df["Close"].iloc[-1] > stock_df["Close"].iloc[0] else "Bearish"
        with insight_cols[i]:
            st.markdown(f"""
            **{stock} Insights**  
            - **Avg Close Price**: ${avg_close:.2f}  
            - **Volatility (Std Dev)**: ${volatility:.2f}  
            - **Recent Trend**: {recent_trend}  
            - **Data Points**: {len(stock_df)}  
            """)

# -------------------------
# UPDATED: Smaller Comparative Price Chart
# -------------------------
st.subheader("📈 Comparative Price Movement")
price_fig = go.Figure()
for stock in selected_stocks:
    stock_df = filtered_df[filtered_df["Source"] == stock]
    price_fig.add_trace(go.Scatter(
        x=stock_df["Date"],
        y=stock_df["Close"],
        mode="lines",
        name=stock
    ))
price_fig.update_layout(
    template="plotly_dark",
    height=400,  # Smaller height
    xaxis_title="Date",
    yaxis_title="Close Price ($)"
)
st.plotly_chart(price_fig, use_container_width=True)

# -------------------------
# UPDATED: Smaller Candlestick Chart (for first selected stock) and Volume (Side-by-Side)
# -------------------------
if selected_stocks:
    primary_stock = selected_stocks[0]
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"📊 {primary_stock} Candlestick Chart")
        stock_df = filtered_df[filtered_df["Source"] == primary_stock]
        fig = go.Figure(data=[go.Candlestick(
            x=stock_df["Date"],
            open=stock_df["Open"],
            high=stock_df["High"],
            low=stock_df["Low"],
            close=stock_df["Close"],
            increasing_line_color="#00ff9c",
            decreasing_line_color="#ff4b4b"
        )])
        fig.update_layout(
            template="plotly_dark",
            height=400,  # Smaller height
            xaxis_title="Date",
            yaxis_title="Price ($)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Volume Comparison")
        vol_fig = go.Figure()
        for stock in selected_stocks:
            stock_df = filtered_df[filtered_df["Source"] == stock]
            vol_fig.add_trace(go.Bar(
                x=stock_df["Date"],
                y=stock_df["Volume"],
                name=stock
            ))
        vol_fig.update_layout(
            template="plotly_dark",
            height=400,  # Smaller height
            xaxis_title="Date",
            yaxis_title="Volume"
        )
        st.plotly_chart(vol_fig, use_container_width=True)

# -------------------------
# UPDATED: Smaller Moving Averages Comparison and Correlation (Side-by-Side)
# -------------------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("📉 Moving Averages Comparison")
    ma_fig = go.Figure()
    for stock in selected_stocks:
        stock_df = filtered_df[filtered_df["Source"] == stock].copy()
        stock_df["MA20"] = stock_df["Close"].rolling(20).mean()
        stock_df["MA50"] = stock_df["Close"].rolling(50).mean()
        ma_fig.add_trace(go.Scatter(
            x=stock_df["Date"],
            y=stock_df["MA20"],
            name=f"{stock} MA20",
            line=dict(dash="dash")
        ))
        ma_fig.add_trace(go.Scatter(
            x=stock_df["Date"],
            y=stock_df["MA50"],
            name=f"{stock} MA50",
            line=dict(dash="dot")
        ))
    ma_fig.update_layout(
        template="plotly_dark",
        height=400,  # Smaller height
        xaxis_title="Date",
        yaxis_title="Price ($)"
    )
    st.plotly_chart(ma_fig, use_container_width=True)

with col4:
    st.subheader("🔗 Stock Correlation")
    if len(selected_stocks) > 1:
        pivot_df = filtered_df.pivot(index="Date", columns="Source", values="Close")
        corr = pivot_df.corr()
        heatmap = px.imshow(
            corr,
            text_auto=True,
            title="Correlation Matrix",
            template="plotly_dark"
        )
        heatmap.update_layout(height=400)  # Smaller height
        st.plotly_chart(heatmap, use_container_width=True)
    else:
        st.write("Select at least two stocks to view correlation.")

# -------------------------
# NEW: Trending Insights Section
# -------------------------
st.subheader("🔥 Trending Insights")
st.markdown("**Trending Stocks (Based on Recent Volume)**:")
# Simple trending logic: Sort by average recent volume
trending = filtered_df.groupby("Source")["Volume"].mean().sort_values(ascending=False).head(3)
for stock, vol in trending.items():
    st.markdown(f"- **{stock}**: Avg Volume {vol:,.0f}")

st.markdown("**Useful Links for Trending News:**")
st.markdown("- [Yahoo Finance](https://finance.yahoo.com/) - Real-time stock news")
st.markdown("- [CNBC Markets](https://www.cnbc.com/markets/) - Market trends and analysis")
st.markdown("- [Bloomberg](https://www.bloomberg.com/markets) - Global stock insights")