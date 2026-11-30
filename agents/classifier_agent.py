
import json
from semantic_kernel import Kernel
from tools.classification_tools import (
    get_supported_categories,
    validate_classification
)


class ClassifierAgent:
    def __init__(self, kernel: Kernel):
        self.kernel = kernel

    async def classify(self, ticket: str):
        categories = get_supported_categories()

        prompt = f"""
        You are a customer support ticket classifier.

        Classify the ticket into exactly one category:
        {categories}

        Return only valid JSON in this format:
        {{
            "category": "billing",
            "confidence": 0.95,
            "reason": "The customer reports a duplicate charge."
        }}

        Ticket: {ticket}
        """

        result = await self.kernel.invoke_prompt(prompt)
        data = json.loads(str(result))

        category = data["category"].lower()
        confidence = float(data["confidence"])

        valid, message = validate_classification(category, confidence)

        if not valid:
            raise ValueError(message)

        return {
            "category": category,
            "confidence": confidence,
            "reason": data["reason"]
        }
