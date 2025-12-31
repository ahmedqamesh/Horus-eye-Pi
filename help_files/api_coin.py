from pycoingecko import CoinGeckoAPI
import pandas as pd
import plotly.graph_objects as go
import plotly.offline as pyo


cg = CoinGeckoAPI()
bitcoin_data = cg.get_coin_market_chart_by_id(
    id="bitcoin",
    vs_currency="usd",
    days=30
)

# Build DataFrame
data = pd.DataFrame(bitcoin_data["prices"], columns=["TimeStamp", "Price"])
data["Date"] = pd.to_datetime(data["TimeStamp"], unit="ms")

# Aggregate to daily OHLC
candlestick_data = (
    data.groupby(data.Date.dt.date)
        .agg(Price_min=("Price", "min"),
             Price_max=("Price", "max"),
             Price_open=("Price", "first"),
             Price_close=("Price", "last"))
)

# Create candlestick chart
fig = go.Figure(
    data=[
        go.Candlestick(
            x=candlestick_data.index,
            open=candlestick_data["Price_open"],
            high=candlestick_data["Price_max"],
            low=candlestick_data["Price_min"],
            close=candlestick_data["Price_close"],
        )
    ]
)

fig.update_layout(
    xaxis_rangeslider_visible=False,
    xaxis_title="Date",
    yaxis_title="Price (USD)",
    title="Bitcoin Price – Last 30 Days"
)

# Save to HTML
pyo.plot(fig, filename="./Bitcoin_candlestick_graph.html", auto_open=True)
