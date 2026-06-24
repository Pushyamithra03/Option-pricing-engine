from src.utils import get_stock_data
from src.volatility import historical_volatility
from src.black_scholes import call_price
from src.visualization import plot_stock_price

ticker = "AAPL"

data = get_stock_data(
    ticker,
    "2020-01-01",
    "2025-01-01"
)

prices = data["Close"].squeeze().values

S = float(prices[-1])

vol = historical_volatility(prices)

K = S
T = 1
r = 0.05

price = call_price(
    S,
    K,
    T,
    r,
    vol
)

print("Ticker:", ticker)
print("Current Price:", round(S, 2))
print("Volatility:", round(vol, 4))
print("Call Option Price:", round(price, 4))

# Plot after data has been created
plot_stock_price(data, ticker)
