import json
import re

from backend.core.vectorstore import load_vectorstore
from backend.core.llm import get_llm


def generate_quiz(num_questions):

    print("Loading Vectorstore...")
    vectorstore = load_vectorstore()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 8}
    )

    docs = retriever.invoke(
       "Important concepts, definitions, formulas, headings and key topics from the uploaded PDF."
    )

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    llm = get_llm()

    prompt = f"""
You are an expert AI Teacher.

Your task is to create a high-quality quiz ONLY from the given context.

Instructions:

- Generate exactly {num_questions} multiple-choice questions.
- Every question must have exactly four options.
- Only one option should be correct.
- Questions should cover different topics.
- Do not repeat questions.
- Keep difficulty medium.
- Return ONLY valid JSON.
- Do not write markdown.
- Do not explain anything.

Output format:

[
    {{
        "question":"...",
        "options":[
            "...",
            "...",
            "...",
            "..."
        ],
        "answer":"..."
    }}
]

Context:

{context}
"""

    response = llm.invoke(prompt)

    print("=" * 50)
    print(response.content)
    print("=" * 50)

    content = response.content.strip()

    # Remove markdown if Gemini returns ```json
    content = re.sub(r"^```json", "", content)
    content = re.sub(r"```$", "", content)
    content = content.strip()

    quiz = json.loads(content)

    return quiz