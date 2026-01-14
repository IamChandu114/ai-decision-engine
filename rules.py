def apply_rules(applicant):
    reasons = []

    if applicant["credit_score"] < 600:
        reasons.append("Credit score too low")

    if applicant["income"] < 25000:
        reasons.append("Income below minimum threshold")

    if applicant["loan_amount"] > applicant["income"] * 10:
        reasons.append("Loan amount too high compared to income")

    return reasons
