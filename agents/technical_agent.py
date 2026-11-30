
import json
from semantic_kernel import Kernel
from tools.technical_tools import (
    search_knowledge_base,
    check_solution_relevance
)


class TechnicalAgent:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel

    async def resolve(self, ticket: str):
        # Tool 1: Retrieve relevant support articles
        results = search_knowledge_base(ticket)

        # Tool 2: Check retrieval relevance
        retrieval = check_solution_relevance(results)

        if not retrieval["is_relevant"]:
            return {
                "resolution": "No sufficiently relevant documentation found.",
                "status": "escalation_required",
                "customer_reply": (
                    "We could not find a verified solution for your issue. "
                    "Our support team needs to investigate it further."
                ),
                "sources": []
            }

        prompt = f"""
        You are a Technical Support Specialist.

        Customer issue:
        {ticket}

        Retrieved knowledge base articles:
        {json.dumps(retrieval["articles"])}

        Instructions:
        - Resolve the issue using only the retrieved articles.
        - Do not invent troubleshooting steps.
        - If the articles do not provide a complete solution,
          request human review.
        - Write a professional customer reply.

        Return JSON only:
        {{
            "resolution": "Troubleshooting steps",
            "status": "resolved",
            "customer_reply": "Customer-facing response"
        }}
        """

        response = await self.kernel.invoke_prompt(prompt)
        result = json.loads(str(response))

        return {
            **result,
            "sources": [
                article["id"] for article in retrieval["articles"]
            ]
        }
