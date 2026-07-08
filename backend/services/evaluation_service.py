from backend.core.llm import get_llm


def evaluate_answers(answers):
    score = 0
    total_questions = len(answers)

    wrong_questions = []

    for answer in answers:

        if (
            answer.user_answer.strip().lower()
            ==
            answer.correct_answer.strip().lower()
        ):
            score += 1

        else:
            wrong_questions.append(
                f"""
Question: {answer.question}
Your Answer: {answer.user_answer}
Correct Answer: {answer.correct_answer}
"""
            )

    llm = get_llm()

    if len(wrong_questions) == 0:

        feedback = "Excellent! You answered all questions correctly."

    else:

        prompt = f"""
You are an AI Study Mentor.

The student attempted a quiz.

Wrong Questions:

{chr(10).join(wrong_questions)}

Give:

1. Motivation
2. Weak topics
3. Improvement tips

Keep response under 120 words.
"""

        feedback = llm.invoke(prompt).content

    return {
        "score": score,
        "total_questions": total_questions,
        "feedback": feedback
    }