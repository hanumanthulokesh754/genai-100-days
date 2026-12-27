import os
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from groq import Groq
from pydantic import BaseModel

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
app = FastAPI()

STYLES = {
    "short": "Write the summary in 1 or 2 short sentences.",
    "bullets": "Write the summary as 3 to 5 bullet points. Put them in one string, each line starting with '- '.",
    "eli5": "Write the summary in very simple words, like explaining to a 5 year old.",
}


class SummarizeRequest(BaseModel):
    text: str
    style: Literal["short", "bullets", "eli5"] = "short"


class Summary(BaseModel):
    title: str
    summary: str
    tags: list[str]


@app.post("/summarize", response_model=Summary)
def summarize(data: SummarizeRequest):
    if len(data.text.strip()) < 20:
        raise HTTPException(status_code=400, detail="Text is too short. Send at least 20 characters.")

    system_prompt = (
        "You summarize text. Respond with JSON only, using exactly these keys: "
        "title, summary, tags. "
        "title: a short title. "
        f"summary: {STYLES[data.style]} "
        "tags: a list of 3 relevant keywords."
    )

    for attempt in range(2):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": data.text},
                ],
                response_format={"type": "json_object"},
            )
            raw = response.choices[0].message.content
            return Summary.model_validate_json(raw)
        except Exception as e:
            print("Attempt failed:", e)

    raise HTTPException(status_code=502, detail="The AI did not return valid JSON. Please try again.")