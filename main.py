from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeInput(BaseModel):
    code: str


@app.get("/")
def home():
    return {"status": "Code Review AI running"}


@app.post("/review")
def review_code(data: CodeInput):

    prompt = f"""
You are a senior software engineer and security expert.

Analyze this code:

{data.code}

Return response in this format:

BUGS:
(list)

IMPROVEMENTS:
(list)

OPTIMIZED_CODE:
(provide rewritten code)

SECURITY_NOTES:
(list)
"""

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500
        )

        text = completion.choices[0].message.content

        return {
            "analysis": text,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
