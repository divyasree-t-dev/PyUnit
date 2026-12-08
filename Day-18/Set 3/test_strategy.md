# Test Strategy – Discount Defect

## 1. Defect Description

The support team reported that discounts were applied twice
when customers used a coupon and loyalty reward together.

The defect caused customers to receive an incorrect final price.

## 2. Automated Testing

Automated pytest tests are used to reproduce the defect
and verify the corrected discount calculation.

Test cases include:
- Coupon and loyalty discount combination
- Coupon-only and loyalty-only scenarios
- Maximum discount cap of 30%
- Invalid prices and discount values
- Exception handling using pytest.raises
- Shared state reset using an autouse fixture

Automated tests can be executed repeatedly and help
prevent the same defect from appearing again.

## 3. Manual Testing

Manual testing is useful for checking the complete
customer checkout experience.

A tester can:
- Apply a coupon through the checkout page
- Redeem loyalty rewards
- Verify the displayed discount
- Check the final payable amount
- Confirm that the order summary is correct

Manual testing also helps identify usability issues
that automated unit tests may not detect.

## 4. Performance Testing

Performance testing can be performed after functional
testing is successful.

It helps verify how the discount service behaves when
many customers apply coupons and loyalty rewards at
the same time.

Tools such as Locust or JMeter can be used to simulate
multiple users and measure response time and throughput.

## 5. Conclusion

Automated tests verify discount calculation logic,
manual tests validate the customer experience, and
performance tests evaluate the system under load.

All three approaches help improve software quality.