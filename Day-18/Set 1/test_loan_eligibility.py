
import os
import pytest
from dataclasses import replace

from loan_eligibility import (
    Applicant,
    check_age,
    check_income,
    get_credit_score_band,
    check_employment,
    check_existing_loans,
    is_loan_eligible
)

# MODULE-SCOPED FIXTURE
# Created once and reused throughout this test module.
@pytest.fixture(scope="module")
def module_applicant():
    return Applicant(
        name="Divya",
        age=25,
        monthly_income=60000,
        emi=20000,
        credit_score=780,
        employment_type="salaried",
        existing_loans=1
    )

# FUNCTION-SCOPED FIXTURE
# A fresh applicant object is created for each test.
@pytest.fixture(scope="function")
def applicant(module_applicant):
    return replace(module_applicant)

# ==========================================
# RULE 1: AGE TESTS
# ==========================================

@pytest.mark.smoke
@pytest.mark.regression
def test_valid_age():
    assert check_age(25) is True

@pytest.mark.regression
def test_age_below_minimum():
    assert check_age(18) is False

@pytest.mark.parametrize("age", [21, 60])
def test_age_boundaries(age):
    assert check_age(age) is True

def test_age_above_maximum():
    assert check_age(61) is False

def test_negative_age_raises_exception():
    with pytest.raises(ValueError):
        check_age(-1)

# ==========================================
# RULE 2: INCOME TESTS
# ==========================================

@pytest.mark.smoke
def test_valid_income():
    assert check_income(60000, 20000) is True

@pytest.mark.regression
def test_insufficient_income():
    assert check_income(50000, 20000) is False

def test_income_boundary():
    assert check_income(60000, 20000) is True

def test_zero_income_raises_exception():
    with pytest.raises(ValueError):
        check_income(0, 20000)

def test_zero_emi_raises_exception():
    with pytest.raises(ValueError):
        check_income(60000, 0)

# ==========================================
# RULE 3: CREDIT SCORE TESTS
# ==========================================

@pytest.mark.parametrize(
    "score, expected_category, expected_rate",
    [
        (750, "Excellent", 8.5),
        (780, "Excellent", 8.5),
        (700, "Good", 9.5),
        (720, "Good", 9.5),
        (650, "Average", 11.0),
        (680, "Average", 11.0),
        (300, "Low", 0.0),
        (649, "Low", 0.0),
    ]
)
@pytest.mark.regression
def test_credit_score_bands(
    score,
    expected_category,
    expected_rate
):
    result = get_credit_score_band(score)

    assert result["category"] == expected_category
    assert result["interest_rate"] == expected_rate

@pytest.mark.parametrize("score", [299, 901])
def test_invalid_credit_score(score):
    with pytest.raises(ValueError):
        get_credit_score_band(score)

# ==========================================
# RULE 4: EMPLOYMENT TESTS
# ==========================================

@pytest.mark.smoke
def test_salaried_employment():
    assert check_employment("salaried", 25000) is True

def test_self_employed_valid_income():
    assert check_employment("self-employed", 40000) is True

def test_self_employed_boundary_income():
    assert check_employment("self-employed", 30000) is True

def test_self_employed_low_income():
    assert check_employment("self-employed", 29999) is False

def test_invalid_employment_type():
    with pytest.raises(ValueError):
        check_employment("unemployed", 40000)

# ==========================================
# RULE 5: EXISTING LOAN TESTS
# ==========================================

def test_existing_loans_valid():
    assert check_existing_loans(1) is True

def test_existing_loans_boundary():
    assert check_existing_loans(2) is True

def test_existing_loans_exceed_limit():
    assert check_existing_loans(3) is False

def test_negative_existing_loans():
    with pytest.raises(ValueError):
        check_existing_loans(-1)

# ==========================================
# RULE 6: FINAL LOAN DECISION
# ==========================================

@pytest.mark.smoke
@pytest.mark.regression
def test_loan_approval(applicant):
    assert is_loan_eligible(applicant) is True

@pytest.mark.regression
def test_loan_rejection_due_to_age(applicant):
    applicant.age = 18

    assert is_loan_eligible(applicant) is False

def test_loan_rejection_due_to_credit_score(applicant):
    applicant.credit_score = 649

    assert is_loan_eligible(applicant) is False

def test_loan_rejection_due_to_existing_loans(applicant):
    applicant.existing_loans = 3

    assert is_loan_eligible(applicant) is False

def test_empty_applicant_name(applicant):
    applicant.name = ""

    with pytest.raises(ValueError):
        is_loan_eligible(applicant)

def test_invalid_applicant_object():
    with pytest.raises(ValueError):
        is_loan_eligible(None)

# ==========================================
# CONDITIONAL SKIP TEST
# ==========================================

@pytest.mark.skipif(
    os.getenv("RUN_SLOW_TESTS") != "1",
    reason="Optional extended test; set RUN_SLOW_TESTS=1 to enable."
)
def test_extended_loan_validation(applicant):
    assert is_loan_eligible(applicant) is True