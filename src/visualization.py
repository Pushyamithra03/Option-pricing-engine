import matplotlib.pyplot as plt

def plot_stock_price(data, ticker):

    plt.figure(figsize=(10, 5))

    plt.plot(data.index, data["Close"])

    plt.title(f"{ticker} Stock Price")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.grid(True)

    plt.savefig(f"plots/{ticker}_price.png")

    print(f"Graph saved to plots/{ticker}_price.png")
