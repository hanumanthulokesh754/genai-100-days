import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def count(text):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": text}],
        max_tokens=50,
    )
    print("Text:", text[:40], "...")
    print("  prompt tokens:", response.usage.prompt_tokens)
    print("  characters   :", len(text))
    print()


count("Hello")
count("Hello, how are you today?")
count("Retrieval-Augmented Generation lets a model use your own documents.")
count("Antidisestablishmentarianism")