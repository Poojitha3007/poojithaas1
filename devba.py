def process_loan(customer_id, age, salary, existing_loan,
                 credit_score, employment_type,
                 requested_loan, tenure):

    if age < 18 or age > 60:
        return {
            "status": "REJECTED",
            "reason": "Invalid age"
        }

    if salary <= 0:
        return {
            "status": "REJECTED",
            "reason": "Invalid salary"
        }

    if existing_loan < 0:
        return {
            "status": "REJECTED",
            "reason": "Invalid existing loan"
        }

    if credit_score < 300 or credit_score > 900:
        return {
            "status": "REJECTED",
            "reason": "Invalid credit score"
        }

    if credit_score < 600:
        return {
            "status": "REJECTED",
            "reason": "Poor credit score"
        }

    if existing_loan > 500000:
        return {
            "status": "REJECTED",
            "reason": "Existing loan exceeds threshold"
        }

    if tenure <= 0:
        return {
            "status": "REJECTED",
            "reason": "Invalid loan tenure"
        }

    if requested_loan <= 0:
        return {
            "status": "REJECTED",
            "reason": "Invalid requested loan"
        }
    monthly_existing_loan = existing_loan / 12
    debt_to_income = (monthly_existing_loan / salary) * 100
    if debt_to_income > 50:
        return {
            "status": "REJECTED",
            "reason": "High debt-to-income ratio",
            "debt_to_income": round(debt_to_income, 2)
        }
    if employment_type.lower() == "government":
        eligible_amount = salary * 20
        interest_rate = 7.0
    elif employment_type.lower() == "private":
        eligible_amount = salary * 15
        interest_rate = 8.5
    elif employment_type.lower() == "self-employed":
        eligible_amount = salary * 12
        interest_rate = 10.0
    else:
        return {
            "status": "REJECTED",
            "reason": "Invalid employment type"
        }
    if requested_loan > eligible_amount:
        return {
            "status": "REJECTED",
            "reason": "Requested amount exceeds eligible amount",
            "eligible_amount": round(eligible_amount, 2),
            "debt_to_income": round(debt_to_income, 2)
        }
    monthly_rate = interest_rate / 12 / 100
    months = tenure * 12
    emi = (
        requested_loan
        * monthly_rate
        * (1 + monthly_rate) ** months
        / ((1 + monthly_rate) ** months - 1)
    )
    return {
        "customer_id": customer_id,
        "status": "APPROVED",
        "debt_to_income": round(debt_to_income, 2),
        "eligible_amount": round(eligible_amount, 2),
        "interest_rate": interest_rate,
        "emi": round(emi, 2),
        "employment_type": employment_type
    }
if __name__ == "__main__":
    result = process_loan(
        "C001",
        30,
        50000,
        100000,
        750,
        "Government",
        500000,
        5
    )
    print("================================")
    print("       BANKING LOAN SYSTEM")
    print("================================")
    print("Customer ID:", result.get("customer_id", "N/A"))
    print("Status:", result["status"])

    if result["status"] == "APPROVED":
        print("Debt-to-Income Ratio:",
              result["debt_to_income"], "%")
        print("Eligible Loan Amount:",
              result["eligible_amount"])
        print("Interest Rate:",
              result["interest_rate"], "%")
        print("EMI:",
              result["emi"])
    else:
        print("Reason:", result["reason"])