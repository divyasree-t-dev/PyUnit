import pytest

from discount_engine import (
    calculate_final_price,
    discount_state,
    DiscountError
)

def test_coupon_and_loyalty_not_double_applied():
    """Coupon 10% + loyalty 5% should give 15% discount."""

    result = calculate_final_price(
        price=1000,
        coupon_discount=10,
        loyalty_discount=5
    )

    assert result == 850.00

    assert discount_state["applied_discounts"] == [
        "coupon",
        "loyalty"
    ]

def test_coupon_only():
    result = calculate_final_price(
        price=1000,
        coupon_discount=10
    )

    assert result == 900.00

def test_loyalty_only():
    result = calculate_final_price(
        price=1000,
        loyalty_discount=5
    )

    assert result == 950.00

def test_no_discount():
    result = calculate_final_price(price=1000)

    assert result == 1000.00

@pytest.mark.parametrize(
    "coupon, loyalty, expected",
    [
        (10, 5, 850.00),
        (20, 10, 700.00),
        (25, 15, 700.00),
        (30, 30, 700.00),
        (0, 40, 700.00)
    ]
)
def test_discount_cap(coupon, loyalty, expected):
    result = calculate_final_price(
        price=1000,
        coupon_discount=coupon,
        loyalty_discount=loyalty
    )

    assert result == expected

@pytest.mark.parametrize(
    "price",
    [0, -100, -1]
)
def test_invalid_price(price):
    with pytest.raises(DiscountError):
        calculate_final_price(price)

@pytest.mark.parametrize(
    "discount",
    [-1, 101]
)
def test_invalid_coupon_discount(discount):
    with pytest.raises(DiscountError):
        calculate_final_price(
            price=1000,
            coupon_discount=discount
        )

def test_invalid_loyalty_discount():
    with pytest.raises(DiscountError):
        calculate_final_price(
            price=1000,
            loyalty_discount=101
        )

def test_non_numeric_price():
    with pytest.raises(DiscountError):
        calculate_final_price("invalid")

def test_non_numeric_discount():
    with pytest.raises(DiscountError):
        calculate_final_price(
            price=1000,
            coupon_discount="ten"
        )

def test_boolean_price():
    with pytest.raises(DiscountError):
        calculate_final_price(True)

def test_boolean_discount():
    with pytest.raises(DiscountError):
        calculate_final_price(
            price=1000,
            coupon_discount=True
        )

def test_discount_state_is_updated():
    calculate_final_price(
        price=1000,
        coupon_discount=10,
        loyalty_discount=5
    )

    assert len(discount_state["applied_discounts"]) == 2