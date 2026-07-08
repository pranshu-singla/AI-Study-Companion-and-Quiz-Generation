import streamlit as st
import requests

# -------------------------------
# Page Config (ONLY ONCE)
# -------------------------------
st.set_page_config(
    page_title="AI Study Companion",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# Load CSS
# -------------------------------
def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# -------------------------------
# Hero Section
# -------------------------------

st.markdown("""
<div class="hero-card">

# 🤖 Personalized AI Study Companion

### Learn Faster • Revise Better • Test Smarter

Upload your study material and let AI become your personal tutor.

</div>
""", unsafe_allow_html=True)

# -------------------------------
# Metrics
# -------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
    <h3>📄 Pages</h3>
    <h2>0</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
    <h3>🧩 Chunks</h3>
    <h2>0</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
    <h3>💬 Questions</h3>
    <h2>0</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
    <h3>🏆 Quiz Score</h3>
    <h2>0%</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

response = requests.get(
    "http://127.0.0.1:8000/dashboard"
)

stats = response.json()

# -------------------------------
# Upload PDF
# -------------------------------

st.subheader("📄 Upload Study Material")

uploaded_file = st.file_uploader(
    "Choose PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Upload PDF", use_container_width=True):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        response = requests.post(
            "http://127.0.0.1:8000/upload",
            files=files
        )
        
        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error(response.text)

st.divider()

