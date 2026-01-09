import streamlit as st

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Ghulam Hussain Tunio | Portfolio",
    page_icon="🤖",
    layout="centered"
)

# ------------------ Header ------------------
st.title("👋 Ghulam Hussain Tunio")
st.subheader("Python Developer | Generative AI | NLP | Machine Learning")

st.markdown(
    """
    A passionate and detail-oriented Python Developer with a strong focus on  
    **Artificial Intelligence, Natural Language Processing (NLP), and Machine Learning**.
    """
)

st.divider()

# ------------------ About Me ------------------
st.header("🧠 About Me")

st.markdown(
    """
    I am **Ghulam Hussain Tunio**, a Python Developer who enjoys transforming complex ideas
    into practical, scalable, and user-friendly solutions.

    My work revolves around building intelligent systems using Python, modern deep learning
    frameworks, and transformer-based models. I have hands-on experience in developing
    backend services, deploying AI models, and creating interactive applications that
    bridge the gap between data and real-world impact.

    I believe in writing **clean, maintainable code** and understanding the **core concepts**
    behind the technology—not just using tools. Whether it’s text processing, model
    optimization, or application deployment, I approach every problem with curiosity,
    precision, and a problem-solving mindset.
    """
)

# ------------------ Technical Focus ------------------
st.header("🔧 Technical Focus")

tech_col1, tech_col2 = st.columns(2)

with tech_col1:
    st.markdown(
        """
        - Python Development  
        - Machine Learning  
        - Deep Learning  
        - Natural Language Processing (NLP)
        """
    )

with tech_col2:
    st.markdown(
        """
        - Transformer Models  
        - Flask & Streamlit  
        - Backend APIs  
        - Model Deployment
        """
    )

# ------------------ Vision ------------------
st.header("🚀 Vision")

st.markdown(
    """
    To grow as a professional AI developer, build impactful intelligent systems,
    and contribute to the global tech ecosystem through **innovation, learning,
    and collaboration**.
    """
)

# ------------------ Projects (Placeholder) ------------------
st.header("📂 Projects")

st.info(
    """
    🚧 Projects section coming soon!

    Planned work includes:
    - Text Summarization System (BART, Transformers)
    - Sentiment Analysis API (BERT)
    - NLP-powered Web Apps (Flask + Streamlit)
    - Generative AI Applications
    """
)

# ------------------ Contact ------------------
st.header("📬 Contact")

st.markdown(
    """
    📧 **Email:** your-email@example.com  
    💼 **LinkedIn:** linkedin.com/in/your-profile  
    🧑‍💻 **GitHub:** github.com/your-username
    """
)

st.divider()
st.caption("© 2026 Ghulam Hussain Tunio | Built with Streamlit 🚀")
