from src.black_scholes import call_price
from src.monte_carlo import monte_carlo_call
from src.binomial_tree import binomial_call

S = 100
K = 100
T = 1
r = 0.05
sigma = 0.2

print("Black-Scholes :", round(call_price(S,K,T,r,sigma),4))
print("Monte Carlo   :", round(monte_carlo_call(S,K,T,r,sigma),4))
print("Binomial Tree :", round(binomial_call(S,K,T,r,sigma),4))
