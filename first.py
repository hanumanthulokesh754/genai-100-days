import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

question=input("Ask something: ")
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "system", "content": "you are a helpful tutuor. Always answer in a simple english with a short example"},
    {"role":"user","content":question}],
)

print(response.choices[0].message.content)