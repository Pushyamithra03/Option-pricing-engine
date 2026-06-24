from src.black_scholes import call_price

def test_call_price():

    price = call_price(
        100,
        100,
        1,
        0.05,
        0.2
    )

    assert round(price, 2) == 10.45
