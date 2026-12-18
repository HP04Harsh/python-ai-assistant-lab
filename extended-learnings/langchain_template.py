import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address
import uvicorn

load_dotenv()

api_key = os.getenv("GROQ_APIKEY") or os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("Set GROQ_APIKEY or GROQ_API_KEY in your .env file.")

app = FastAPI(title="Rate Limiter")
limiter = Limiter(key_func=get_remote_address)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.state.limiter = limiter

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    api_key=api_key,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an expert {role} from Harsh Gym, Gondia. Always answer in {language}."),
        ("human", "{query}"),
    ]
)

chain = prompt | llm | StrOutputParser()


@app.post("/chat", tags=["ask_ai"])
@limiter.limit("2/minute")
def chat_assistant(request: Request, query: str) -> str:
    if query.strip().lower() in {"exit", "bye"}:
        return "Bye Bye!"

    return chain.invoke(
        {
            "role": "Gym Manager",
            "language": "Hinglish",
            "query": query,
        }
    )


if __name__ == "__main__":
    uvicorn.run("langchain_template:app", reload=True)