
POLICIES = {
    "duplicate_charge": (
        "If a customer is charged twice, verify both transactions. "
        "If both are successful, escalate for a billing review. "
        "Do not promise an automatic refund."
    ),
    "refund": (
        "Refund eligibility must be checked against the original transaction "
        "and applicable refund policy."
    ),
    "payment_failed": (
        "A failed payment should not be treated as a successful charge. "
        "Check the transaction status before advising the customer."
    )
}

TRANSACTIONS = {
    "CUST-1001": [
        {"id": "TXN101", "amount": 999, "status": "success"},
        {"id": "TXN102", "amount": 999, "status": "success"}
    ],
    "CUST-1002": [
        {"id": "TXN103", "amount": 499, "status": "failed"}
    ]
}


def lookup_billing_policy(issue: str):
    """Find the relevant billing policy."""
    issue = issue.lower()

    if "twice" in issue or "duplicate" in issue:
        return POLICIES["duplicate_charge"]
    if "refund" in issue:
        return POLICIES["refund"]

    return POLICIES["payment_failed"]


def verify_transaction(customer_id: str):
    """Retrieve transaction records for a customer."""
    return TRANSACTIONS.get(customer_id, [])
