import streamlit as st
import requests
st.subheader("📝 Generate Quiz")

num_questions = st.slider(
    "Number of Questions",
    5,
    20,
    10
)

# Generate Quiz
if st.button("Generate Quiz", use_container_width=True):

    response = requests.post(
        "http://127.0.0.1:8000/quiz",
        json={
            "num_questions": num_questions
        }
    )

    if response.status_code == 200:

        # Quiz ko session me save karo
        st.session_state.quiz = response.json()["quiz"]

    else:
        st.error(response.text)
        
        
# Quiz Display
if "quiz" in st.session_state:

    quiz = st.session_state.quiz

    for i, q in enumerate(quiz):

        st.markdown(f"### Question {i+1}")

        st.radio(
            q["question"],
            q["options"],
            key=f"q{i}"
        )

        st.divider()
        
if st.button("Submit Quiz", use_container_width=True):

        score = 0

        st.header("📊 Quiz Result")

        for i, q in enumerate(quiz):

            selected = st.session_state[f"q{i}"]

            if selected == q["answer"]:

                score += 1

                st.success(
                    f"✅ Question {i+1}: Correct"
                )

            else:

                st.error(
                    f"❌ Question {i+1}: Wrong"
                )

                st.write(
                    f"Your Answer: {selected}"
                )

                st.write(
                    f"Correct Answer: {q['answer']}"
                )

            st.divider()

        st.success(
            f"🎯 Final Score: {score}/{len(quiz)}"
        )

        accuracy = score / len(quiz) * 100

        st.info(
            f"Accuracy: {accuracy:.1f}%"
        )