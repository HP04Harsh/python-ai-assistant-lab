import groq,os
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_APIKEY"))
MODEL = os.getenv("GROQ_MODEL")

while True:
    query = input("You: ").lower().strip()

    if query in ["exit","bye"]:
        print("😊 GoodBye!")
        break

    response = client.chat.completions.create(
        model=MODEL,
        messages = [
            {"role":"system","content":"You are a helpful assistant"},
            {"role":"user","content":query}
        ],
        temperature=0
    )    
    result = response.choices[0].message.content
    print(result)