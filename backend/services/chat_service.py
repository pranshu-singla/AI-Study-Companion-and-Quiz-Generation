from backend.core.llm import get_llm
from backend.core.vectorstore import load_vectorstore


def ask_question(question):

    print("Step 1: Loading Vectorstore")
    vectorstore = load_vectorstore()

    print("Step 2: Creating Retriever")
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    print("Step 3: Retrieving Documents")
    docs = retriever.invoke(question)
    print("Documents Found:", len(docs))

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    print("Step 4: Loading LLM")
    llm = get_llm()

    print("Step 5: Sending Prompt")
    prompt = f"""
You are an AI Study Assistant.

Answer ONLY from the context below.

If the answer is not available, reply:

'I could not find this information in the uploaded PDF.'

Context:

{context}

Question:

{question}
"""

    response = llm.invoke(prompt)
    
    print("Step 6: Response Received")

    return response.content