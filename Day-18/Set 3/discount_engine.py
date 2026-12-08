discount_state = {
    "applied_discounts": []
}

class DiscountError(ValueError):
    """Raised when discount input is invalid."""
    pass

def calculate_final_price(price, coupon_discount=0, loyalty_discount=0):

    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise DiscountError("Price must be a valid number.")

    if price <= 0:
        raise DiscountError("Price must be greater than zero.")

    discounts = [coupon_discount, loyalty_discount]

    for discount in discounts:
        if not isinstance(discount, (int, float)) or isinstance(discount, bool):
            raise DiscountError("Discount must be a valid number.")

        if discount < 0 or discount > 100:
            raise DiscountError("Discount must be between 0 and 100.")

    if coupon_discount > 0:
        discount_state["applied_discounts"].append("coupon")

    if loyalty_discount > 0:
        discount_state["applied_discounts"].append("loyalty")

    # FIX: Apply each discount only once
    total_discount = coupon_discount + loyalty_discount

    # INTENTIONALBUG: Loyalty discount is applied twice
    # total_discount = coupon_discount + loyalty_discount

    # if coupon_discount > 0 and loyalty_discount > 0:
        # total_discount += loyalty_discount

    # Maximum discount allowed is 30%
    total_discount = min(total_discount, 30)

    final_price = price * (1 - total_discount / 100)

    return round(final_price, 2)