from pydantic import BaseModel
from typing import Optional, List
from app.llm_client import query_llm
import json

class InputPayload(BaseModel):
    productUrl: str
    sessionId: str
    cartContents: Optional[str] = None
    trafficSource: Optional[str] = None
    callbackUrl: Optional[str] = None

class OutputPayload(BaseModel):
    action: str
    products: Optional[List[str]] = None
    message: str

    @staticmethod
    async def generate(payload: InputPayload):
        # Build structured prompt for LLM
        prompt = f"""
        Shopper is viewing {payload.productUrl}.
        Session: {payload.sessionId}.
        Cart: {payload.cartContents}.
        Traffic Source: {payload.trafficSource}.

        You are a Real-Time Shopping Assistant.
        Respond ONLY with valid JSON in this schema:
        {{
          "action": "<show_comparison|upsell_bundle|faq_response>",
          "products": ["SKU_123", "SKU_456"],
          "message": "Helpful message to guide shopper"
        }}
        """

        try:
            llm_response = await query_llm(prompt)

            # Extract JSON string from LLM response
            content = llm_response["choices"][0]["message"]["content"].strip()

            # Parse JSON safely
            parsed = json.loads(content)

            return OutputPayload(**parsed)

        except Exception:
            # Fallback dummy response if LLM fails or returns invalid JSON
            return OutputPayload(
                action="show_comparison",
                products=["SKU_123", "SKU_456"],
                message="Here’s a side-by-side comparison to help you decide."
            )