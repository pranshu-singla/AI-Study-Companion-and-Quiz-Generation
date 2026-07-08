import os
import shutil

from utils.pdf_loader import load_pdf
from utils.text_splitter import split_documents
from backend.core.vectorstore import create_vectorstore
from backend.core.retriever import create_retriever
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
from backend.services.dashboard_service import (
    update_pages,
    update_chunks
)


def process_pdf(file):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # Save PDF
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    print("✅ PDF Saved")

    # Read PDF
    documents = load_pdf(file_path)

    print(f"Pages : {len(documents)}")

    # Split PDF
    chunks = split_documents(documents)

    print(f"Chunks : {len(chunks)}")

# .........................................
    documents = load_pdf(file_path)

    update_pages(len(documents))

    print(f"Pages : {len(documents)}")

    chunks = split_documents(documents)

    update_chunks(len(chunks))

    print(f"Chunks : {len(chunks)}")

# ...........................................
    # Create Vector Store
    vectorstore = create_vectorstore(chunks)

    print("✅ Vector Store Created")
    
    retriever = create_retriever(vectorstore)

    results = retriever.invoke("What is Artificial Intelligence?")

    print("=" * 60)

    for i, doc in enumerate(results, start=1):  

        print(f"\nChunk {i}\n")

        print(doc.page_content[:300])

    return {
        "filename": file.filename,
        "pages": len(documents),
        "chunks": len(chunks),
        "message": "PDF Processed Successfully"
    }