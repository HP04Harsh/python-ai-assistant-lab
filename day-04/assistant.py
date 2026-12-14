from datetime import datetime
import json
import os
from dotenv import load_dotenv
import groq

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_APIKEY"))
MODEL = os.getenv("GROQ_MODEL")


# 1. Actual Python functions the model can call
def get_currentTime() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_weather(city: str) -> str:
    # Replace with a real weather API call when ready
    return f"Weather in {city}: 28°C, clear sky"


TOOL_FUNCTIONS = {
    "get_currentTime": get_currentTime,
    "get_weather": get_weather,
}


# 2. Helper to build Groq-compatible tool schemas
def create_tool(tool_name: str, desc: str, param_name: str | None = None, param_desc: str = ""):
    properties = {}
    required = []

    if param_name:
        properties[param_name] = {
            "type": "string",
            "description": param_desc or f"Value for {param_name}",
        }
        required.append(param_name)

    return {
        "type": "function",
        "function": {
            "name": tool_name,
            "description": desc,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": required,
            },
        },
    }


available_tools = [
    create_tool("get_currentTime", "Use this function to get current time"),
    create_tool("get_weather", "Use this function to know current city weather", "city", "Name of the city"),
]

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

while True:
    query = input("You: ").strip()

    if query.lower() in ["exit", "bye"]:
        print("😊 GoodBye!")
        break

    if not query:
        continue

    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=available_tools,
        tool_choice="auto",
    )

    assistant_msg = response.choices[0].message

    # Check if the model requested any tool calls
    if assistant_msg.tool_calls:
        # Append the assistant's tool-call request to conversation history
        messages.append({
            "role": "assistant",
            "content": assistant_msg.content or "",
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in assistant_msg.tool_calls
            ],
        })

        for tool_call in assistant_msg.tool_calls:
            func_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments or "{}")

            func = TOOL_FUNCTIONS.get(func_name)
            if func:
                tool_output = func(**arguments) if arguments else func()
            else:
                tool_output = f"Error: unknown tool '{func_name}'"

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(tool_output),
            })

        # Second call: send tool results back so the model forms the final reply
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
        )
        final_text = final_response.choices[0].message.content
        messages.append({"role": "assistant", "content": final_text})
        print(f"AI: {final_text}")
    else:
        reply_text = assistant_msg.content
        messages.append({"role": "assistant", "content": reply_text})
        print(f"AI: {reply_text}")