
import os
import asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion

from agents.classifier_agent import ClassifierAgent
from agents.billing_agent import BillingAgent
from agents.technical_agent import TechnicalAgent

load_dotenv()

kernel = Kernel()
kernel.add_service(
    OpenAIChatCompletion(
        ai_model_id="openai/gpt-oss-20b",
        async_client=AsyncOpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )
    )
)


async def main():
    classifier = ClassifierAgent(kernel)
    billing = BillingAgent(kernel)
    technical = TechnicalAgent(kernel)

    ticket = "My application crashes whenever I upload a PDF."

    classification = await classifier.classify(ticket)
    print("\nCLASSIFICATION:", classification)

    if classification["category"] == "billing":
        result = await billing.resolve(ticket, "CUST-1001")

    elif classification["category"] == "technical":
        result = await technical.resolve(ticket)

    else:
        print("No specialist implemented for this category yet.")
        return

    print("\nSPECIALIST RESULT")
    print("-----------------")
    print("Resolution:", result["resolution"])
    print("Status:", result["status"])
    print("Customer Reply:", result["customer_reply"])

    if "sources" in result:
        print("Knowledge Sources:", result["sources"])


if __name__ == "__main__":
    asyncio.run(main())
