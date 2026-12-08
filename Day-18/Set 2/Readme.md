
# Day 18 – Set 2: Booking Service with Mocked DAO

## Objective

To unit-test a travel booking service without connecting to
a real database or payment gateway.

## Technologies

- Python
- pytest
- unittest.mock
- Mock
- MagicMock
- patch
- pytest-cov

## Project Components

1. BookingDAO – Database operations.
2. PaymentGateway – Payment processing.
3. BookingService – Main booking business logic.

## Testing Features

- Successful booking
- Payment failure
- Payment declined
- Database failure
- Seat availability validation
- Parametrized seat tests
- Mock return_value
- Mock side_effect
- assert_called_once_with
- assert_not_called
- Datetime mocking using patch
- Exception testing using pytest.raises

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run all tests

```bash
python -m pytest -v
```

## Run coverage

```bash
python -m pytest --cov=booking_service --cov-report=term-missing --cov-report=html
```

## Enforce 90% coverage

```bash
python -m pytest --cov=booking_service --cov-report=term-missing --cov-report=html --cov-fail-under=90
```

## View HTML Report

```powershell
start htmlcov/index.html
```

## Mocking Explanation

Mocking replaces real dependencies with simulated objects.

The BookingDAO and PaymentGateway are mocked so that tests
can execute without a real database or payment transaction.

return_value simulates a predefined response.

side_effect simulates exceptions or different responses.

patch temporarily replaces datetime functionality to
test time-dependent booking rules.
