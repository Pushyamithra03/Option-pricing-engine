# Option Pricing Engine

A quantitative finance project implementing multiple option pricing models using Python.

## Features

* Black-Scholes Option Pricing
* Monte Carlo Simulation
* Binomial Tree Pricing
* Greeks Calculation (Delta, Gamma, Vega, Theta, Rho)
* Historical Volatility Estimation
* Real Market Data using Yahoo Finance
* Stock Price Visualization
* Unit Testing with Pytest

## Project Structure

```
Option-pricing-engine/
│
├── data/
├── notebooks/
├── plots/
├── src/
│   ├── black_scholes.py
│   ├── monte_carlo.py
│   ├── binomial_tree.py
│   ├── greeks.py
│   ├── volatility.py
│   ├── visualization.py
│   └── utils.py
│
├── tests/
├── main.py
└── README.md
```

## Models Implemented

### Black-Scholes Model

Used to compute theoretical prices of European options.

### Monte Carlo Simulation

Simulates thousands of possible future stock prices and estimates option value using expected discounted payoff.

### Binomial Tree Model

Discrete-time option pricing framework using a recombining tree structure.

## Example Output

```
Black-Scholes : 10.4506
Monte Carlo   : 10.4267
Binomial Tree : 10.4306
```

## Historical Volatility

The project downloads historical stock prices and computes annualized volatility using logarithmic returns.

Example:

```
Ticker: AAPL
Current Price: 248.83
Volatility: 0.3164
Call Option Price: 36.9616
```

## Installation

```bash
git clone https://github.com/Pushyamithra03/Option-pricing-engine.git
cd Option-pricing-engine

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
python3 main.py
```

## Testing

```bash
python3 -m pytest
```

## Technologies Used

* Python
* NumPy
* SciPy
* Pandas
* Matplotlib
* yFinance
* Pytest

## Author

Pushya Mithra

