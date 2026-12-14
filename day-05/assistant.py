import json
import os
from dotenv import load_dotenv
import groq

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_APIKEY"))
MODEL = os.getenv("GROQ_MODEL")


# ==============================================================================
# 1. File Handling Tools
# ==============================================================================
def read_file(file_path: str) -> str:
    """Reads and returns the text content of a file safely."""
    if not os.path.exists(file_path):
        return f"Error: The file '{file_path}' was not found."

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            if not content.strip():
                return f"Notice: The file '{file_path}' is empty."
            return content
    except Exception as e:
        return f"Error reading file '{file_path}': {str(e)}"


def list_files(directory: str = ".") -> str:
    """Lists text and document files available in the directory."""
    try:
        entries = os.listdir(directory)
        files = [f for f in entries if os.path.isfile(os.path.join(directory, f))]
        if not files:
            return f"No files found in directory '{directory}'."
        return f"Available files in '{directory}':\n" + "\n".join(f"- {f}" for f in files)
    except Exception as e:
        return f"Error listing directory '{directory}': {str(e)}"


TOOL_FUNCTIONS = {
    "read_file": read_file,
    "list_files": list_files,
}


# ==============================================================================
# 2. Helper to build Groq-compatible tool schemas
# ==============================================================================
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
    create_tool(
        "read_file",
        "Reads the full text content of a document or file.",
        "file_path",
        "The relative or absolute path to the file (e.g., 'notes.txt', 'data.csv')",
    ),
    create_tool(
        "list_files",
        "Lists all available files in a given directory.",
        "directory",
        "Directory path to scan (use '.' for current folder)",
    ),
]


# ==============================================================================
# 3. Chat & Document Q&A Loop
# ==============================================================================
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI Document Assistant. You can inspect the current "
            "directory, read documents, explain their contents, and answer specific "
            "questions based on the file data."
        ),
    }
]

print("🤖 AI File Reader & Document Q&A Assistant ready! (Type 'exit' to quit)\n")

while True:
    query = input("You: ").strip()

    if query.lower() in ["exit", "bye", "quit"]:
        print("😊 Goodbye!")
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

        # Second call: send file content / tool output back to model for final answer
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
        )
        final_text = final_response.choices[0].message.content
        messages.append({"role": "assistant", "content": final_text})
        print(f"AI: {final_text}\n")
    else:
        reply_text = assistant_msg.content
        messages.append({"role": "assistant", "content": reply_text})
        print(f"AI: {reply_text}\n")