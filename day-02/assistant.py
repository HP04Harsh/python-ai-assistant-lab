import groq,os
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_APIKEY"))
MODEL = os.getenv("GROQ_MODEL")

messages = [
      {"role":"system","content":"You are a helpful assistant. Always check the full conversation history before answering."}
]

while True:
    query = input("You: ").strip()

    if query.lower() in ["exit","bye"]:
        print("😊 GoodBye!")
        break
    
    messages.append({"role":"user","content":query})

    response = client.chat.completions.create(
        model=MODEL,
        messages = messages,
        temperature=0,
    )    
    result = response.choices[0].message.content
    messages.append({"role":"assistant","content":result})
    print(result)

