# Day 18 – Set 3: Defect Reproduction and Fix

## Business Scenario

A defect was reported where discounts were applied twice
when a coupon and loyalty reward were used together.

## Files

- discount_engine.py – Discount calculation logic
- test_discount_engine.py – Automated test cases
- conftest.py – Autouse fixture for shared state reset
- pytest.ini – Pytest configuration
- test_strategy.md – Testing strategy

## Setup

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Reproduce the Defect

```bash
python -m pytest -v test_discount_engine.py::test_coupon_and_loyalty_not_double_applied
```

The test is expected to fail before the fix.

## Run All Tests

```bash
python -m pytest -v
```

## Generate Coverage Report

```bash
python -m pytest --cov=discount_engine --cov-report=term-missing --cov-report=html
```

## Enforce 90% Coverage

```bash
python -m pytest --cov=discount_engine --cov-report=term-missing --cov-report=html --cov-fail-under=90
```

## Expected Result

All tests should pass after fixing the discount calculation.
The code coverage requirement is at least 90%.
