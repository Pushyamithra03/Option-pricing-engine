import numpy as np

def historical_volatility(prices):

    returns = np.log(
        prices[1:] / prices[:-1]
    )

    volatility = (
        np.std(returns)
        * np.sqrt(252)
    )

    return volatility
