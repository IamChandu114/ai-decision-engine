from model import predict_risk
from rules import apply_rules

def make_decision(applicant):
    rules_result = apply_rules(applicant)

    ml_score = predict_risk([
        applicant["income"],
        applicant["credit_score"],
        applicant["loan_amount"]
    ])

    decision = "APPROVED"
    explanation = []

    if rules_result:
        decision = "REJECTED"
        explanation.extend(rules_result)

    if ml_score < 0.5:
        decision = "REJECTED"
        explanation.append("ML model predicts high risk")

    return {
        "decision": decision,
        "risk_score": round(ml_score, 2),
        "explanation": explanation
    }
