import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))
messages=[
    {"role":"system","content":"you are a helpful tutor answer in simple english"}
]

def chat(user_text):
    messages.append({"role":"user","content":user_text})

    response=client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
    )

    answer=response.choices[0].message.content

    messages.append({"role":"assistant","content":answer})
    return answer

while True:
    q=input("You: ")
    if q.lower()=="exit":
        break
    print("AI:",chat(q))