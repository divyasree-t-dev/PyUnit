from dataclasses import dataclass

# Applicant details
@dataclass
class Applicant:
    name: str
    age: int
    monthly_income: float
    emi: float
    credit_score: int
    employment_type: str
    existing_loans: int


# Rule 1: Age eligibility
def check_age(age):
    if not isinstance(age, int) or isinstance(age, bool):
        raise ValueError("Age must be an integer.")

    if age < 0:
        raise ValueError("Age cannot be negative.")

    return 21 <= age <= 60


# Rule 2: Income eligibility
def check_income(monthly_income, emi):
    if monthly_income <= 0:
        raise ValueError("Monthly income must be positive.")

    if emi <= 0:
        raise ValueError("EMI must be positive.")

    return monthly_income >= 3 * emi


# Rule 3: Credit score classification
def get_credit_score_band(credit_score):
    if not isinstance(credit_score, int) or isinstance(credit_score, bool):
        raise ValueError("Credit score must be an integer.")

    if credit_score < 300 or credit_score > 900:
        raise ValueError("Credit score must be between 300 and 900.")

    if credit_score >= 750:
        return {
            "category": "Excellent",
            "interest_rate": 8.5
        }

    elif credit_score >= 700:
        return {
            "category": "Good",
            "interest_rate": 9.5
        }

    elif credit_score >= 650:
        return {
            "category": "Average",
            "interest_rate": 11.0
        }

    else:
        return {
            "category": "Low",
            "interest_rate": 0.0
        }


# Rule 4: Employment eligibility
def check_employment(employment_type, monthly_income):
    employment_type = employment_type.lower()

    if employment_type == "salaried":
        return True

    elif employment_type == "self-employed":
        return monthly_income >= 30000

    else:
        raise ValueError("Invalid employment type.")


# Rule 5: Existing loan eligibility
def check_existing_loans(existing_loans):
    if not isinstance(existing_loans, int) or isinstance(existing_loans, bool):
        raise ValueError("Existing loan count must be an integer.")

    if existing_loans < 0:
        raise ValueError("Existing loan count cannot be negative.")

    return existing_loans <= 2


# Validate applicant details
def validate_applicant(applicant):
    if not isinstance(applicant, Applicant):
        raise ValueError("Invalid applicant object.")

    if not applicant.name.strip():
        raise ValueError("Applicant name cannot be empty.")

    if not check_age(applicant.age):
        return False

    if not check_income(applicant.monthly_income, applicant.emi):
        return False

    if get_credit_score_band(applicant.credit_score)["category"] == "Low":
        return False

    if not check_employment(
        applicant.employment_type,
        applicant.monthly_income
    ):
        return False

    if not check_existing_loans(applicant.existing_loans):
        return False

    return True


# Rule 6: Final loan decision
def is_loan_eligible(applicant):
    return validate_applicant(applicant)
