# 🤖 CodeRefine AI

CodeRefine AI is an AI-powered code review tool that analyzes source code, identifies bugs, suggests improvements, and generates optimized code automatically.

It is designed to be simple, fast, and practical for developers who want instant feedback on their code.

---

## 🚀 Features

• Paste code in any programming language
• Auto language detection or manual selection
• AI-powered analysis including:

* Bug detection
* Code improvement suggestions
* Optimized code generation

• Clean developer-style dashboard UI
• One-click apply optimized code

---

## 🧰 Tech Stack

Frontend:

* HTML
* Tailwind CSS

Backend:

* Python (FastAPI)

AI Model:

* Groq LLaMA (via Groq API)

---

## 📂 Project Structure

```
code-review-ai/
│
├── index.html        # Frontend UI
├── main.py           # FastAPI backend
├── .env              # API key configuration
├── .gitignore
├── venv/
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/VENKATASANDEEPJ/code-review-ai.git
cd code-review-ai
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```
pip install fastapi uvicorn python-dotenv groq
```

---

### 4️⃣ Configure API key

Create a `.env` file in project root:

```
OPENAI_API_KEY=your_groq_api_key_here
```

---

### 5️⃣ Run backend server

```
uvicorn main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### 6️⃣ Run frontend

Open `index.html` in your browser.

---

## 🧠 How CodeRefine AI Works

1. User pastes code into editor
2. Frontend sends code to FastAPI backend
3. Backend sends structured prompt to AI model
4. AI responds with:

```
BUGS:
IMPROVEMENTS:
OPTIMIZED_CODE:
```

5. Frontend displays each section clearly
6. Optimized code can be applied instantly

---

## 📈 Planned Enhancements

• Syntax highlighting editor
• Loading animations
• Better error handling UI
• Online deployment
• User authentication
• Project saving system

---

## 👨‍💻 Author

J Venkata Sandeep
GitHub: [https://github.com/VENKATASANDEEPJ](https://github.com/VENKATASANDEEPJ)

---

## ⭐ Support

If you find this project useful, give it a star on GitHub ⭐

---

Built with passion for AI and clean developer tools 🚀
