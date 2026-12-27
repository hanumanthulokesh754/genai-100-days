\# GenAI 100 Days



Learning LLMs and RAG from scratch, one small project a day.



\## Day 5: Summarizer API

A FastAPI app that summarizes text in 3 styles (short, bullets, eli5) and returns validated JSON.



\### Setup

```

python -m venv venv

venv\\Scripts\\activate

pip install groq python-dotenv fastapi uvicorn

```

Create a `.env` file:

```

GROQ\_API\_KEY=your\_key\_here

```



\### Run

```

uvicorn day5\_api:app --reload

```

Open http://127.0.0.1:8000/docs to test.



\### Example request

```json

{"text": "Your paragraph here...", "style": "bullets"}

```



\## Progress

\- Day 1: First LLM call, chat loop

\- Day 2: Structured JSON output with Pydantic

\- Day 3: FastAPI endpoint

\- Day 4: Conversation memory

\- Day 5: Summarizer API with styles and error handling

