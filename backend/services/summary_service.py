from backend.core.vectorstore import load_vectorstore
from backend.core.llm import get_llm


def generate_summary(summary_type: str):

    # Load Vector Database
    vectorstore = load_vectorstore()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 10}
    )

    docs = retriever.invoke(
        "Summarize the uploaded PDF."
    )

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    if summary_type == "short":
        instruction = "Generate a concise summary in 5-8 bullet points."

    elif summary_type == "medium":
        instruction = "Generate a detailed summary using headings and bullet points."

    else:
        instruction = """
Generate comprehensive study notes.

Include:
- Headings
- Important Concepts
- Definitions
- Key Points
- Examples
"""

    prompt = f"""
You are an expert AI Teacher.

Use ONLY the context below.

{instruction}

Context:

{context}
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content