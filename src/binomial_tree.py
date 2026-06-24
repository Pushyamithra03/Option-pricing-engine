import numpy as np

def binomial_call(S, K, T, r, sigma, N=100):

    dt = T / N

    u = np.exp(sigma * np.sqrt(dt))
    d = 1 / u

    p = (np.exp(r * dt) - d) / (u - d)

    stock_prices = np.array([
        S * (u ** j) * (d ** (N - j))
        for j in range(N + 1)
    ])

    option_values = np.maximum(
        stock_prices - K,
        0
    )

    for i in range(N - 1, -1, -1):
        option_values = np.exp(-r * dt) * (
            p * option_values[1:i+2]
            + (1 - p) * option_values[0:i+1]
        )

    return option_values[0]
