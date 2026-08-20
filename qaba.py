from devba import process_loan


passed = 0
failed = 0


def test_case(name, actual, expected):
    global passed
    global failed

    if actual == expected:
        print(name + " : PASSED")
        passed += 1
    else:
        print(name + " : FAILED")
        print("Expected:", expected)
        print("Actual:", actual)
        failed += 1


print("======================================")
print("       BANKING LOAN QA TEST")
print("======================================")


result = process_loan(
    "C001",
    18,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "1. Minimum Age",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C002",
    60,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "2. Maximum Age",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C003",
    30,
    0,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "3. Invalid Salary",
    result["reason"],
    "Invalid salary"
)


result = process_loan(
    "C004",
    30,
    50000,
    0,
    599,
    "Government",
    500000,
    5
)

test_case(
    "4. Poor Credit Score",
    result["reason"],
    "Poor credit score"
)


result = process_loan(
    "C005",
    30,
    50000,
    500001,
    750,
    "Government",
    500000,
    5
)

test_case(
    "5. Existing Loan Exceeds Threshold",
    result["reason"],
    "Existing loan exceeds threshold"
)


result = process_loan(
    "C006",
    30,
    10000,
    100000,
    750,
    "Government",
    100000,
    5
)

test_case(
    "6. High Debt-to-Income Ratio",
    result["reason"],
    "High debt-to-income ratio"
)


result = process_loan(
    "C007",
    30,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "7. Government Employment",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C008",
    30,
    50000,
    0,
    750,
    "Private",
    500000,
    5
)

test_case(
    "8. Private Employment",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C009",
    30,
    50000,
    0,
    750,
    "Self-Employed",
    400000,
    5
)

test_case(
    "9. Self-Employed",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C010",
    30,
    50000,
    0,
    750,
    "Student",
    300000,
    5
)

test_case(
    "10. Invalid Employment Type",
    result["reason"],
    "Invalid employment type"
)


result = process_loan(
    "C011",
    30,
    50000,
    0,
    750,
    "Government",
    1000000,
    5
)

test_case(
    "11. Boundary Loan Amount",
    result["status"],
    "APPROVED"
)


result = process_loan(
    "C012",
    30,
    50000,
    0,
    750,
    "Government",
    1000001,
    5
)

test_case(
    "12. Loan Above Eligible Amount",
    result["status"],
    "REJECTED"
)


result = process_loan(
    "C013",
    30,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "13. EMI Calculation",
    result["emi"] > 0,
    True
)


result = process_loan(
    "C014",
    17,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "14. Below Minimum Age",
    result["reason"],
    "Invalid age"
)


result = process_loan(
    "C015",
    61,
    50000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "15. Above Maximum Age",
    result["reason"],
    "Invalid age"
)


result = process_loan(
    "C016",
    30,
    -1000,
    0,
    750,
    "Government",
    500000,
    5
)

test_case(
    "16. Negative Salary",
    result["reason"],
    "Invalid salary"
)


result = process_loan(
    "C017",
    30,
    50000,
    -100,
    750,
    "Government",
    500000,
    5
)

test_case(
    "17. Negative Existing Loan",
    result["reason"],
    "Invalid existing loan"
)


result = process_loan(
    "C018",
    30,
    50000,
    0,
    901,
    "Government",
    500000,
    5
)

test_case(
    "18. Invalid Credit Score",
    result["reason"],
    "Invalid credit score"
)


result = process_loan(
    "C019",
    30,
    50000,
    0,
    750,
    "Government",
    500000,
    0
)

test_case(
    "19. Invalid Loan Tenure",
    result["reason"],
    "Invalid loan tenure"
)


result = process_loan(
    "C020",
    30,
    50000,
    0,
    750,
    "Government",
    0,
    5
)
test_case(
    "20. Invalid Requested Loan",
    result["reason"],
    "Invalid requested loan"
)
print()
print("======================================")
print("              QA SUMMARY")
print("======================================")
print("Total Tests:", passed + failed)
print("Passed:", passed)
print("Failed:", failed)
if failed == 0:
    print("ALL QA TESTS PASSED")
else:
    print("QA TESTS FAILED")
    exit(1)