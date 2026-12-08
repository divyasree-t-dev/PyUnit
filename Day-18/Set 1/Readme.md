# Day 18 – Set 1: Loan Rules Test Suite

## Objective
To provide regression protection for the bank's loan eligibility business rules using pytest.

## Technologies
- Python
- pytest
- pytest-cov
- unittest / dataclasses

## Business Rules
1. Age eligibility: 21 to 60 years.
2. Monthly income must be at least three times EMI.
3. Credit score classification.
4. Employment eligibility.
5. Maximum two existing loans.
6. Final loan approval decision.

## Test Features
- Positive tests
- Negative tests
- Boundary and edge tests
- Parametrized credit score tests
- Exception testing using pytest.raises
- Function-scoped and module-scoped fixtures
- Smoke and regression markers
- Conditional test skipping
- Code coverage measurement

## Installation

```bash
pip install -r requirements.txt
```

## Run all tests

```bash
pytest -v
```

## Run smoke tests

```bash
pytest -m smoke -v
```

## Run regression tests

```bash
pytest -m regression -v
```

## Generate coverage report

```bash
pytest --cov=loan_eligibility --cov-report=term-missing --cov-report=html
```

## Coverage Target

The business module should achieve more than 90% code coverage.

HTML coverage report is generated inside the htmlcov folder.

## Conditional Test

The optional extended test is skipped by default.

To enable it in Windows PowerShell:

```powershell
$env:RUN_SLOW_TESTS="1"
pytest -v
```

## Important Note

Code coverage measures which parts of the source code are executed during testing. It does not guarantee that the business logic is correct or that all possible inputs and scenarios have been tested.
