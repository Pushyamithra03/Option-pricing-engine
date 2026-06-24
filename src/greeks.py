import numpy as np
from scipy.stats import norm


def delta_call(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return norm.cdf(d1)


def delta_put(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return norm.cdf(d1) - 1


def gamma(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return norm.pdf(d1) / (
        S * sigma * np.sqrt(T)
    )


def vega(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    return (
        S
        * norm.pdf(d1)
        * np.sqrt(T)
    )


def theta_call(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    term1 = (
        -S
        * norm.pdf(d1)
        * sigma
        / (2 * np.sqrt(T))
    )

    term2 = (
        -r
        * K
        * np.exp(-r * T)
        * norm.cdf(d2)
    )

    return term1 + term2


def rho_call(S, K, T, r, sigma):
    d1 = (
        np.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    return (
        K
        * T
        * np.exp(-r * T)
        * norm.cdf(d2)
    )
