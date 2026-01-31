from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("OPENAI_API_KEY"))

# FastAPI app
app = FastAPI()

# Enable CORS (frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input model
class CodeInput(BaseModel):
    code: str


@app.get("/")
def home():
    return {"status": "CodeRefine AI running successfully"}


@app.post("/review")
def review_code(data: CodeInput):

    prompt = f"""
You are a senior software engineer and expert code reviewer.

The user may send code in ANY programming language.

Analyze the following code carefully.

Code:
{data.code}

You MUST follow this EXACT structure:

BUGS:
- list real syntax or logical errors
- if none exist, write: No bugs found

IMPROVEMENTS:
- list useful best practices or readability tips (optional)

OPTIMIZED_CODE:
(provide ONLY the final working optimized code.
NO notes.
NO explanations.
NO markdown.
ONLY pure code)

Rules:
- Do NOT invent problems
- Do NOT repeat the input unless needed
- Be practical and accurate
"""

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,   # lower = more stable results
            max_tokens=700
        )

        analysis = completion.choices[0].message.content

        return {
            "analysis": analysis,
            "status": "success"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
