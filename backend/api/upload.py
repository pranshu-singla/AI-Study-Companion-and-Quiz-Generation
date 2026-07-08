# from fastapi import APIRouter, UploadFile, File
# from utils.pdf_loader import load_pdf
# from utils.text_splitter import split_documents
# from backend.core.vectorstore import create_vectorstore
# import shutil
# import os

# from utils.pdf_loader import load_pdf

# router = APIRouter()

# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# @router.post("/upload")
# async def upload_pdf(file: UploadFile = File(...)):

#     file_path = os.path.join(UPLOAD_FOLDER, file.filename)

#     # Save PDF
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     print("PDF Saved Successfully")

#     # Read PDF
#     documents = load_pdf(file_path)

#     # Split PDF into chunks
#     chunks = split_documents(documents)

#     print("Total Pages:", len(documents))
#     print("Total Chunks:", len(chunks))

#     print("First Chunk:")
#     print(chunks[0].page_content[:500])
    
#     vectorstore = create_vectorstore(chunks)

#     print("Vector Database Created Successfully")

#     return {
#         "filename": file.filename,
#         "message": "PDF Uploaded Successfully",
#         "pages": len(documents),
#         "chunks": len(chunks)
#     }
    
    
    
from fastapi import APIRouter, UploadFile, File

from backend.services.pdf_service import process_pdf


router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    result = process_pdf(file)

    return result