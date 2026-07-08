from pathlib import Path
from langchain_community.vectorstores import FAISS
from backend.core.embeddings import get_embedding_model

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "vectorstore"


def create_vectorstore(chunks):

    embedding = get_embedding_model()

    vectorstore = FAISS.from_documents(
        chunks,
        embedding
    )

    vectorstore.save_local(str(DB_PATH))

    print("Saved Successfully")
    print(DB_PATH)

    return vectorstore


def load_vectorstore():

    embedding = get_embedding_model()

    return FAISS.load_local(
        str(DB_PATH),
        embedding,
        allow_dangerous_deserialization=True
    )