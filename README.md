# 🤖 Personalized AI Study Companion & Quiz Generation Engine

An AI-powered study assistant that helps students learn smarter by transforming PDF study materials into interactive learning experiences.

The application allows users to upload PDFs, ask questions, generate summaries, create quizzes, and monitor learning progress through an intuitive dashboard.

---

## 🚀 Features

### 📄 PDF Upload
- Upload study material in PDF format
- Automatic text extraction
- Intelligent text chunking
- FAISS vector indexing

### 💬 AI Chat
- Ask questions directly from uploaded PDFs
- Context-aware responses using Retrieval-Augmented Generation (RAG)

### 📝 AI Summary
- Generate concise summaries
- Capture key concepts
- Improve revision efficiency

### 🎯 Quiz Generation
- Automatically generate MCQ quizzes
- Instant evaluation
- Accuracy calculation

### 📊 Dashboard
- Total PDF Pages
- Generated Chunks
- Questions Asked
- Quiz Score

### 🧠 AI Agents
- Study Agent
- Quiz Agent
- Summary Agent
- Evaluation Agent
- Planner Agent

---

# 🏗️ Project Architecture

```
Frontend (Streamlit)
        │
        ▼
FastAPI Backend
        │
        ▼
Business Services
        │
        ▼
RAG Pipeline
        │
 ┌──────────────┐
 │ PDF Loader   │
 │ Text Splitter│
 │ Embeddings   │
 │ FAISS Index  │
 └──────────────┘
        │
        ▼
Google Gemini LLM
```

---

# 📂 Project Structure

```
AI_Study_Companion/
│
├── agents/
├── backend/
│   ├── api/
│   ├── core/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── assets/
│   ├── pages/
│   └── app.py
│
├── uploads/
├── utils/
├── requirements.txt
└── README.md
```

---

# ⚙️ Tech Stack

### Frontend
- Streamlit

### Backend
- FastAPI

### AI
- Google Gemini
- LangChain

### Vector Database
- FAISS

### Embeddings
- Google Generative AI Embeddings

### Language
- Python

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/pranshu-singla/AI-Study-Companion-and-Quiz-Generation.git

cd AI-Study-Companion-and-Quiz-Generation
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=your_google_api_key
```

---

# ▶️ Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend runs on

```
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

```bash
streamlit run frontend/app.py
```

---

# 📌 API Endpoints

| Method | Endpoint | Description |
|----------|----------|-------------|
| POST | `/upload` | Upload PDF |
| POST | `/chat` | Ask Questions |
| POST | `/summary` | Generate Summary |
| POST | `/quiz` | Generate Quiz |
| GET | `/dashboard` | Dashboard Statistics |
| GET | `/health` | Health Check |

---

# 📈 Workflow

1. Upload PDF
2. Extract text
3. Split into chunks
4. Create embeddings
5. Store in FAISS
6. Ask AI questions
7. Generate summaries
8. Generate quizzes
9. Track learning progress

---

# 🎯 Future Improvements

- User Authentication
- Learning Analytics
- Progress Charts
- PDF Highlighting
- Voice Assistant
- Flashcards
- Export Notes
- Multi-PDF Support
- Learning Planner
- Cloud Deployment

---

# 👨‍💻 Author

**Pranshu Singla**

GitHub:
https://github.com/pranshu-singla

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.
