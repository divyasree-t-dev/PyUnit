# Set 1 – Loan Rules Test Design

## Business Scenario
A bank wants regression protection for its loan eligibility rules.

## Test Design Table

| Rule | Test Type | Test Input | Expected Result |
|---|---|---|---|
| Age | Positive | Age = 25 | Pass |
| Age | Negative | Age = 18 | Fail |
| Age | Boundary | Age = 21 | Pass |
| Age | Boundary | Age = 60 | Pass |
| Age | Edge | Age = 61 | Fail |
| Income | Positive | Income = 60000, EMI = 20000 | Pass |
| Income | Negative | Income = 50000, EMI = 20000 | Fail |
| Income | Boundary | Income = 60000, EMI = 20000 | Pass |
| Income | Invalid | Income = 0 | Raise ValueError |
| Credit Score | Positive | Score = 780 | Excellent |
| Credit Score | Boundary | Score = 750 | Excellent |
| Credit Score | Boundary | Score = 700 | Good |
| Credit Score | Boundary | Score = 650 | Average |
| Credit Score | Edge | Score = 300 | Low |
| Credit Score | Invalid | Score = 901 | Raise ValueError |
| Employment | Positive | Salaried | Pass |
| Employment | Positive | Self-employed, income = 40000 | Pass |
| Employment | Boundary | Self-employed, income = 30000 | Pass |
| Employment | Negative | Self-employed, income = 29999 | Fail |
| Employment | Invalid | Unknown employment type | Raise ValueError |
| Existing Loans | Positive | 1 existing loan | Pass |
| Existing Loans | Boundary | 2 existing loans | Pass |
| Existing Loans | Negative | 3 existing loans | Fail |
| Existing Loans | Invalid | -1 existing loan | Raise ValueError |
| Final Decision | Positive | All rules satisfied | Approve |
| Final Decision | Negative | One rule fails | Reject |

## Invalid Input Test Cases

- Negative age
- Zero monthly income
- Zero EMI
- Credit score below 300
- Credit score above 900
- Invalid employment type
- Negative existing loan count
- Empty applicant name
- Invalid applicant object
