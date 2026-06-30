"""
AI Agents — 02: Tools & Function Calling
=========================================

An LLM only outputs text. To make it *do* things (fetch data, do math, call
your APIs), you give it "tools" — functions it can ask you to run. The LLM
returns a structured request like {"tool": "get_weather", "args": {...}},
your code runs the function, and you feed the result back.

This file shows:
  1. How you DESCRIBE tools to the LLM (JSON schema).
  2. A local "router" that maps a tool name -> Python function.
  3. A mock that simulates the model choosing a tool, so it runs offline.
"""

import json


# ---------------------------------------------------------------------------
# 1. The actual tools (plain Python functions)
# ---------------------------------------------------------------------------
def get_weather(city: str) -> dict:
    """Pretend to look up weather. In reality you'd call a weather API."""
    fake_db = {"delhi": 38, "london": 14, "tokyo": 22}
    return {"city": city, "temp_c": fake_db.get(city.lower(), 25)}


def add_numbers(a: float, b: float) -> dict:
    return {"result": a + b}


# A registry mapping tool name -> function (your "tool router")
TOOLS = {
    "get_weather": get_weather,
    "add_numbers": add_numbers,
}


# ---------------------------------------------------------------------------
# 2. Tool DESCRIPTIONS — this JSON schema is what you send to the LLM so it
#    knows what tools exist and what arguments they take.
# ---------------------------------------------------------------------------
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current temperature for a city",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_numbers",
            "description": "Add two numbers together",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                },
                "required": ["a", "b"],
            },
        },
    },
]


# ---------------------------------------------------------------------------
# 3. Execute whatever tool the model requested
# ---------------------------------------------------------------------------
def run_tool(tool_call: dict):
    name = tool_call["name"]
    args = tool_call["args"]
    if name not in TOOLS:
        return {"error": f"unknown tool {name}"}
    return TOOLS[name](**args)               # call fn with kwargs from the LLM


# ---------------------------------------------------------------------------
# 4. Mock "model decision" — in reality the LLM returns this structure.
# ---------------------------------------------------------------------------
def mock_model_decides(user_message: str) -> dict:
    msg = user_message.lower()
    if "weather" in msg:
        # naive city extraction for the demo
        city = "Tokyo" if "tokyo" in msg else "Delhi"
        return {"name": "get_weather", "args": {"city": city}}
    if "add" in msg or "+" in msg:
        return {"name": "add_numbers", "args": {"a": 2, "b": 3}}
    return None                              # no tool needed


if __name__ == "__main__":
    for question in ["What's the weather in Tokyo?", "Please add 2 + 3"]:
        print(f"\nUser: {question}")
        decision = mock_model_decides(question)
        if decision:
            print(f"  Model wants to call: {decision['name']}({decision['args']})")
            result = run_tool(decision)
            print(f"  Tool result: {json.dumps(result)}")
            # In a real flow you'd send `result` back to the LLM for a final answer.
        else:
            print("  Model answered directly (no tool).")

    # TRY IT YOURSELF:
    # - Add a `search_wikipedia(query)` tool (use the `requests` library).
    # - Register it in TOOLS and TOOL_SCHEMAS.
