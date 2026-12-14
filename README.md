# Python AI Assistant Lab

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Groq](https://img.shields.io/badge/Groq-API-F55036)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A progressive hands-on learning repository for building AI assistants with Python and the Groq API. This project starts with a basic terminal chatbot and advances through conversation memory, system personas, tool calling, and document-based question answering.

## Learning Path

| Module | Focus | Key Concepts |
|---|---|---|
| [`day-01`](./day-01) | Basic AI assistant | Groq client, environment variables, chat completions |
| [`day-02`](./day-02) | Conversational assistant | Conversation history, session context, temperature |
| [`day-03`](./day-03) | Persona-based assistant | System prompts, persona selection, role-specific behavior |
| [`day-04`](./day-04) | Tool-calling assistant | Function schemas, tool selection, tool response loops |
| [`day-05`](./day-05) | Document Q&A assistant | File tools, document reading, context-aware answers |

## Features

- Command-line AI chat interface
- Persistent in-session conversation history
- Multiple selectable assistant personas
- Groq function/tool calling
- Built-in time and weather demonstration tools
- Local file listing and document reading
- Secure API key handling with `python-dotenv`
- Modular day-by-day examples for focused learning

## Tech Stack

- **Language:** Python 3.10+
- **AI Provider:** Groq API
- **Configuration:** `python-dotenv`
- **Interface:** Terminal/command line

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/HP04Harsh/python-ai-assistant-lab.git
cd python-ai-assistant-lab
```

### 2. Create a Virtual Environment

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file inside the day folder you want to run:

```dotenv
GROQ_APIKEY=your_groq_api_key
GROQ_MODEL=your_groq_model_name
```

You can also copy the example file:

```bash
copy .env.example day-01\.env
```

> **Security:** Never commit API keys or `.env` files. Obtain a Groq API key from the [Groq Console](https://console.groq.com/).

### 5. Run an Example

```bash
python day-01/assistant.py
```

Replace `day-01` with `day-02`, `day-03`, `day-04`, or `day-05` to run another module.

## Example Modules

### Basic Chatbot

The Day 1 assistant sends a user prompt to Groq and prints the generated response.

### Conversation Memory

The Day 2 assistant retains the full message history for the active session.

### Assistant Personas

The Day 3 assistant supports personas such as:

- Travel planner
- Fitness coach
- AI career counselor
- CRM executive
- Event catering manager

### Function Calling

The Day 4 assistant demonstrates automatic tool selection for:

- Returning the current time
- Returning simulated weather for a city

### Document Q&A

The Day 5 assistant can list files and read text documents to answer questions based on local content.

## Project Structure

```text
python-ai-assistant-lab/
├── day-01/
│   └── assistant.py
├── day-02/
│   └── assistant.py
├── day-03/
│   └── assistant.py
├── day-04/
│   └── assistant.py
├── day-05/
│   └── assistant.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Learning Goals

This repository is intended to provide practical experience with:

- Python application structure
- Large language model API integration
- Prompt engineering
- Chat history management
- System-role instructions
- Tool/function calling
- Local file operations
- Environment-based configuration
- Secure repository practices

## Limitations

- This is a learning project and is not production-ready.
- The weather function in Day 4 returns demonstration data and should be replaced with a live API for real use.
- File tools in Day 5 operate within the local machine or environment.
- Groq API usage may incur cost depending on the selected model and provider limits.

## Contributing

Contributions are welcome for improvements, fixes, and additional practice modules.

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature
   ```

3. Commit your changes:

   ```bash
   git commit -m "Add your feature"
   ```

4. Push to your branch and open a pull request.

## Author

**HP04Harsh**

- GitHub: [@HP04Harsh](https://github.com/HP04Harsh)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
