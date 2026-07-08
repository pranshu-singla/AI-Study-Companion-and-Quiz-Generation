# from backend.core.vectorstore import load_vectorstore

# questions_asked = 0
# quiz_score = 0


# def get_dashboard_stats():

#     try:
#         vectorstore = load_vectorstore()

#         pages = 0

#         chunks = len(
#             vectorstore.docstore._dict
#         )

#     except:
#         pages = 0
#         chunks = 0

#     return {
#         "pages": pages,
#         "chunks": chunks,
#         "questions": questions_asked,
#         "quiz_score": quiz_score
#     }

dashboard_data = {
    "pages": 0,
    "chunks": 0,
    "questions": 0,
    "quiz_score": 0
}


def update_pages(pages):
    dashboard_data["pages"] = pages


def update_chunks(chunks):
    dashboard_data["chunks"] = chunks


def increment_questions():
    dashboard_data["questions"] += 1


def update_quiz_score(score):
    dashboard_data["quiz_score"] = score


def get_dashboard():
    return dashboard_data