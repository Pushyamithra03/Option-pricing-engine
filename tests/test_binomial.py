from src.binomial_tree import binomial_call

def test_binomial():

    price = binomial_call(
        100,
        100,
        1,
        0.05,
        0.2
    )

    assert abs(price - 10.45) < 0.1
