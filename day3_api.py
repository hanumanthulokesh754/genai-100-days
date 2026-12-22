import os
from dotenv import load_dotenv
from fastapi import FastAPI
from groq import Groq
from pydantic import BaseModel

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
app = FastAPI()


class TextInput(BaseModel):
    text: str


class Summary(BaseModel):
    title: str
    summary: str
    tags: list[str]


@app.get("/")
def home():
    return {"message": "Hello, my API is working"}


@app.post("/summarize", response_model=Summary)
def summarize(data: TextInput):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You summarize text. Respond with JSON only, using exactly these keys: "
                    "title, summary, tags. "
                    "title: a short title for the text. "
                    "summary: 2 sentences summarizing the text. "
                    "tags: a list of 3 relevant keywords."
                ),
            },
            {"role": "user", "content": data.text},
        ],
        response_format={"type": "json_object"},
    )
    raw = response.choices[0].message.content
    return Summary.model_validate_json(raw)