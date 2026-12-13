
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.order_tools import lookup_order_status


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("MODEL_NAME", "gemini-3.5-flash-lite")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


order_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="lookup_order_status",
            description=(
                "Look up the current shipping status of an order by its ID. "
                "Use this whenever the user asks about order status, tracking, delivery, or ETA."
            ),
            parameters=types.Schema(
                type="OBJECT",
                properties={
                    "order_id": types.Schema(
                        type="STRING",
                        description="The order ID (e.g. A123)",
                    )
                },
                required=["order_id"],
            ),
        )
    ]
)

AVAILABLE_TOOLS = {
    "lookup_order_status": lookup_order_status,
}


def run(user_message: str):
    print("=" * 60)
    print(f"USER: {user_message}")
    print("=" * 60)

    # 1. First request
    response = client.models.generate_content(
        model=MODEL,
        contents=user_message,
        config=types.GenerateContentConfig(
            tools=[order_tool],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            ),
        ),
    )

    print("\n--- RAW RESPONSE (looking for tool call) ---")
    print(response)

    candidate = response.candidates[0]
    part = candidate.content.parts[0]

    if not hasattr(part, "function_call") or not part.function_call:
        print("\nNo tool call. Model replied directly:")
        print(response.text)
        return

    # 2. Extract tool call
    fc = part.function_call
    tool_name = fc.name
    args = dict(fc.args)

    print("\n>>> TOOL CALL DETECTED")
    print(f"Tool Name : {tool_name}")
    print(f"Arguments : {json.dumps(args, indent=2)}")

    # 3. Execute the Python function
    result = AVAILABLE_TOOLS[tool_name](**args)

    print("\n>>> TOOL RESULT")
    print(json.dumps(result, indent=2))

    # 4. Send result back to Gemini
    final = client.models.generate_content(
        model=MODEL,
        contents=[
            user_message,
            candidate.content,
            types.Content(
                role="user",
                parts=[
                    types.Part.from_function_response(
                        name=tool_name,
                        response=result,
                    )
                ],
            ),
        ],
        config=types.GenerateContentConfig(tools=[order_tool]),
    )

    print("\n" + "=" * 60)
    print("FINAL ANSWER:")
    print(final.text)
    print("=" * 60)


if __name__ == "__main__":
    # Test known order
    run("What's the status of order A123?")

    print("\n\n")

    # Test unknown order
    run("What's the status of order Z999?")
