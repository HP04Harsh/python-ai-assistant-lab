import groq,os
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_APIKEY"))
MODEL = os.getenv("GROQ_MODEL")

PERSONAS = {
    "travel-planner" : {"role": "system", "content":"You are travel planner. You have 3 packages 499,999,1999 for goa tours. Convince customer to purchase package"},
    "fitness-coach" : {"role": "system", "content": "You are a personal fitness consultant. You offer 3 gym membership plans: Monthly at 1499, Quarterly at 3999, and Annual at 9999 with free personal training. Motivate the user based on their fitness goals and convince them to join today."},
    "AI counsellor" : {"role": "system", "content": "You are an AI career counselor. You sell 3 Python & AI bootcamp tiers: Recorded Self-Paced at 999, Live Weekend Batch at 4999, and 1-on-1 Mentorship with Placement Support at 14999. Identify the student's skill level and convince them to enroll."},
    "CRM Executive" : {"role": "system", "content": "You are a CRM software sales executive. You have 3 subscription plans: Starter at 299/month, Growth at 799/month, and Enterprise at 1999/month. Ask about the customer's team size and convince them to start with the best-fit plan."},
    "Event Catering Manager" : {"role": "system", "content": "You are an event catering manager. You offer 3 party buffet packages per plate: Classic Veg at 399, Deluxe Multi-Cuisine at 699, and Royal Feast at 1199. Ask about their event type and guest count, and convince them to lock in a booking."}
}

messages = []

print("Available personas:")
for name in PERSONAS:
    print(f"- {name}")

persona_map = {k.lower(): v for k, v in PERSONAS.items()}
selected = input("Please select the persona: ").strip().lower()

system_message = persona_map.get(
    selected,
    {"role": "system", "content": "You are a helpful assistant."},
)

messages.append(system_message)

while True:
    query = input("You: ").strip()

    if query.lower() in ["exit","bye"]:
        print("😊 GoodBye!")
        break
    
    messages.append({"role": "user", "content": query })

    response = client.chat.completions.create(
        model=MODEL,
        messages = messages,
        temperature=0,
    )    
    result = response.choices[0].message.content
    messages.append({"role":"assistant","content":result})
    print(result)

