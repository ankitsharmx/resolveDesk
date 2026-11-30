
import json
from semantic_kernel import Kernel
from tools.billing_tools import lookup_billing_policy, verify_transaction


class BillingAgent:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel

    async def resolve(self, ticket: str, customer_id: str):
        policy = lookup_billing_policy(ticket)
        transactions = verify_transaction(customer_id)

        prompt = f"""
        You are a Billing Specialist Agent.

        Customer issue: {ticket}
        Billing policy: {policy}
        Verified transactions: {transactions}

        Use only the supplied policy and transaction records.
        If evidence is insufficient, request human review.
        Never promise a refund without authorization.

        Return JSON only:
        {{
            "resolution": "Your findings",
            "status": "resolved or escalation_required",
            "customer_reply": "A professional reply to the customer"
        }}
        """

        response = await self.kernel.invoke_prompt(prompt)
        return json.loads(str(response))
