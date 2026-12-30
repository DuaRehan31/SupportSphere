
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import lookup_order_status

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Find customer order details using an order ID.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "order_id": types.Schema(
                type=types.Type.STRING,
                description="Customer order ID, for example SS101."
            )
        },
        required=["order_id"]
    )
)

tool = types.Tool(function_declarations=[order_tool])


def run_supportsphere(question):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            tools=[tool],
            system_instruction=(
                "You are SupportSphere, a customer support assistant. "
                "Use the order lookup tool for order-status questions. "
                "Never invent order details."
            )
        )
    )

    function_calls = response.function_calls

    if function_calls:
        call = function_calls[0]

        if call.name == "lookup_order_status":
            result = lookup_order_status(call.args["order_id"])

            follow_up = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[
                    question,
                    response.candidates[0].content,
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name=call.name,
                                response=result
                            )
                        ]
                    )
                ],
                config=types.GenerateContentConfig(tools=[tool])
            )

            return follow_up.text

    return response.text


if __name__ == "__main__":
    question = input("Customer: ")
    print("SupportSphere:", run_supportsphere(question))
