import pytest
from discount_engine import discount_state

@pytest.fixture(autouse=True)
def reset_discount_state():
    # Reset before every test
    discount_state["applied_discounts"].clear()

    yield

    # Clean up after every test
    discount_state["applied_discounts"].clear()