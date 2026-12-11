
import json
import pickle
from pathlib import Path
from io import BytesIO

import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Customer Sentiment AI",
    page_icon="🛍️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

# ================= PROFESSIONAL CSS =================

st.markdown("""
<style>

.stApp {
    background: #f3f6fc;
    color: #172b4d;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.main-title {
    background: linear-gradient(120deg, #102a43, #176b87, #2196b5);
    padding: 42px 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(16,42,67,0.15);
}

.main-title h1 {
    color: white !important;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 10px;
}

.main-title p {
    color: #e5f3fa !important;
    font-size: 16px;
}

.section-title {
    color: #102a43;
    font-size: 23px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 15px;
}

.info-card {
    background: white;
    border: 1px solid #e0e8f0;
    border-radius: 16px;
    padding: 22px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(16,42,67,0.04);
}

.info-card h4 {
    color: #62758a;
    font-size: 14px;
    margin-bottom: 12px;
}

.info-card h2 {
    color: #102a43;
    font-size: 27px;
    margin: 0;
}

.result-card {
    background: white;
    padding: 35px 20px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #e0e8f0;
    box-shadow: 0 5px 20px rgba(16,42,67,0.06);
    margin-top: 12px;
}

.positive {
    color: #139568;
    font-size: 36px;
    font-weight: 800;
}

.negative {
    color: #dc4c4c;
    font-size: 36px;
    font-weight: 800;
}

.result-subtitle {
    color: #64748b;
    font-size: 14px;
}

.resource-card {
    background: white;
    border: 1px solid #e0e8f0;
    padding: 20px;
    border-radius: 15px;
    min-height: 135px;
    margin-bottom: 12px;
}

.resource-card h4 {
    color: #102a43;
    margin-bottom: 10px;
}

.resource-card p {
    color: #64748b;
    font-size: 14px;
}

div.stButton > button {
    background: linear-gradient(120deg, #176b87, #2196b5);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 12px;
    min-height: 48px;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: #102a43;
    color: white;
    border: none;
}

.stTextArea textarea {
    border-radius: 12px;
    border: 1px solid #d5e0eb;
    background: white;
}

div[data-testid="stSelectbox"] {
    background: white;
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #e0e8f0;
}

hr {
    border-color: #dce5ed;
}

.footer {
    text-align: center;
    color: #718096;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# ================= LOAD MODELS =================

@st.cache_resource
def load_models():

    with open(BASE_DIR / "tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)

    with open(BASE_DIR / "config.json", "r") as f:
        config = json.load(f)

    rnn = tf.keras.models.load_model(
        MODEL_DIR / "rnn_model.keras"
    )

    lstm = tf.keras.models.load_model(
        MODEL_DIR / "lstm_model.keras"
    )

    return tokenizer, config, rnn, lstm


try:
    tokenizer, config, rnn_model, lstm_model = load_models()

except Exception as e:
    st.error("Model files load nahi ho sakin.")
    st.code(str(e))
    st.stop()

# ================= HERO HEADER =================

st.markdown("""
<div class="main-title">
    <h1>🛍️ Customer Sentiment Analysis AI</h1>
    <p>Intelligent Customer Review Classification Using Deep Learning</p>
    <p>Basic RNN | LSTM | TensorFlow | Keras</p>
</div>
""", unsafe_allow_html=True)

# ================= TOP INFORMATION CARDS =================

st.markdown('<div class="section-title">📊 Project Overview</div>',
            unsafe_allow_html=True)

a, b, c = st.columns(3)

with a:
    st.markdown("""
    <div class="info-card">
        <h4>BEST PERFORMING MODEL</h4>
        <h2>🧠 LSTM</h2>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="info-card">
        <h4>LSTM ACCURACY</h4>
        <h2>92.73%</h2>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="info-card">
        <h4>LSTM MACRO F1</h4>
        <h2>83.63%</h2>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ================= SENTIMENT ANALYSIS SECTION =================

st.markdown('<div class="section-title">🔍 Analyze Customer Review</div>',
            unsafe_allow_html=True)

left, right = st.columns([1.7, 1], gap="large")

with left:

    st.markdown("### ✍️ Enter Your Review")

    review = st.text_area(
        "Customer Review",
        placeholder="Example: I absolutely love this dress. It is beautiful and comfortable.",
        height=180,
        label_visibility="collapsed"
    )

    st.caption("Enter a customer product review to analyze its sentiment.")

with right:

    st.markdown("### ⚙️ Model Configuration")

    model_name = st.selectbox(
        "Select Deep Learning Model",
        ["LSTM", "Basic RNN"]
    )

    if model_name == "LSTM":
        st.success("LSTM model selected. Best performing model in this project.")
    else:
        st.info("Basic RNN model selected.")

    st.markdown("""
    **Available Models**

    - 🧠 Long Short-Term Memory (LSTM)
    - 🔄 Basic Recurrent Neural Network (RNN)
    """)

st.write("")

# ================= PREDICTION =================

if st.button("🚀 Analyze Sentiment", type="primary",
             use_container_width=True):

    if not review.strip():

        st.warning("Please enter a customer review.")

    else:

        selected_model = (
            lstm_model if model_name == "LSTM"
            else rnn_model
        )

        max_length = int(config.get("max_length", 100))

        sequence = tokenizer.texts_to_sequences([review])

        padded = pad_sequences(
            sequence,
            maxlen=max_length,
            padding="post",
            truncating="post"
        )

        probability = float(
            selected_model.predict(padded, verbose=0)[0][0]
        )

        threshold = 0.5

        if probability >= threshold:
            sentiment = "Positive"
            confidence = probability * 100
            result_class = "positive"
            emoji = "😊"
        else:
            sentiment = "Negative"
            confidence = (1 - probability) * 100
            result_class = "negative"
            emoji = "☹️"

        st.divider()

        st.markdown(
            '<div class="section-title">📈 Sentiment Prediction Result</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="result-card">
                <div class="{result_class}">
                    {emoji} {sentiment}
                </div>
                <h2 style="color:#102a43;">
                    {confidence:.2f}%
                </h2>
                <p class="result-subtitle">Prediction Confidence</p>
                <p><b>Selected Model:</b> {model_name}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown("### Confidence Score")
        st.progress(float(confidence / 100))

        with st.expander("🔎 View Detailed Prediction Information"):

            col1, col2 = st.columns(2)

            col1.metric(
                "Positive Probability",
                f"{probability * 100:.2f}%"
            )

            col2.metric(
                "Negative Probability",
                f"{(1-probability) * 100:.2f}%"
            )

            st.write(f"Decision Threshold: {threshold}")
            st.write(f"Selected Model: {model_name}")

# ================= ABOUT PROJECT =================

st.divider()

st.markdown('<div class="section-title">📌 About This Project</div>',
            unsafe_allow_html=True)

st.markdown("""
This project uses Deep Learning techniques to analyze customer
product reviews and classify them into **Positive** and **Negative**
sentiments.

The application compares two neural network architectures:
**Basic RNN** and **Long Short-Term Memory (LSTM)**.
""")

x, y = st.columns(2)

with x:
    st.markdown("""
    <div class="resource-card">
        <h4>🤖 Deep Learning Models</h4>
        <p>Basic Recurrent Neural Network (RNN)</p>
        <p>Long Short-Term Memory (LSTM)</p>
    </div>
    """, unsafe_allow_html=True)

with y:
    st.markdown("""
    <div class="resource-card">
        <h4>📊 Dataset & Technology</h4>
        <p>Women's Clothing E-Commerce Reviews</p>
        <p>Python | TensorFlow | Keras | Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

# ================= PROJECT RESOURCES =================

st.divider()

st.markdown('<div class="section-title">📚 Project Resources</div>',
            unsafe_allow_html=True)

st.write(
    "Explore the dataset, source code, trained models, "
    "project report, and presentation."
)

st.write("")

r1, r2 = st.columns(2)

with r1:
    st.markdown("""
    <div class="resource-card">
        <h4>📊 Dataset & Code Details</h4>
        <p>Access the complete project source code and download the original dataset.</p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "💻 Dataset & Source Code",
        "https://github.com/muhammad-abdullah306/Customer-Sentiment-Analysis",
        use_container_width=True
    )

    # Excel file creation from original CSV
    @st.cache_data
    def get_excel_file():

        csv_url = "https://raw.githubusercontent.com/muhammad-abdullah306/Customer-Sentiment-Analysis/main/clothing_reviews.csv"

        df = pd.read_csv(csv_url)

        output = BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(
                writer,
                index=False,
                sheet_name="Customer Reviews"
            )

        return output.getvalue()

    try:
        st.download_button(
            label="⬇️ Download Dataset (CSV)",
            data=get_excel_file(),
            file_name="Customer_Sentiment_Dataset.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    except Exception as e:
        st.error("Dataset download nahi ho saka.")
        st.code(str(e))

with r2:
    st.markdown("""
    <div class="resource-card">
        <h4>🤖 Model Demonstration</h4>
        <p>Enter a customer review, select a model, and analyze
        its predicted sentiment using the trained models.</p>
    </div>
    """, unsafe_allow_html=True)

# ================= PROJECT REPORT & PRESENTATION DOWNLOAD =================

r3, r4 = st.columns(2)

with r3:
    st.markdown("""
    <div class="resource-card">
        <h4>📄 Project Report</h4>
        <p>Download the complete Customer Sentiment Analysis AI project report in Microsoft Word format.</p>
    </div>
    """, unsafe_allow_html=True)

    report_path = BASE_DIR / "Customer_Sentiment_Analysis_Report.docx"

    if report_path.exists():
        with open(report_path, "rb") as file:
            report_data = file.read()

        st.download_button(
            label="📄 Download Project Report (Word)",
            data=report_data,
            file_name="Customer_Sentiment_Analysis_Report.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )
    else:
        st.warning("Project Report file not found. Please check the uploaded Word file name.")

with r4:
    st.markdown("""
    <div class="resource-card">
        <h4>📊 Project Presentation</h4>
        <p>Download the Customer Sentiment Analysis AI university presentation in PowerPoint format.</p>
    </div>
    """, unsafe_allow_html=True)

    presentation_path = BASE_DIR / "Customer_Sentiment_Analysis_Presentation.pptx"

    if presentation_path.exists():
        with open(presentation_path, "rb") as file:
            presentation_data = file.read()

        st.download_button(
            label="📊 Download Presentation (PowerPoint)",
            data=presentation_data,
            file_name="Customer_Sentiment_Analysis_Presentation.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            use_container_width=True
        )
    else:
        st.warning("Presentation file not found. Please check the uploaded PowerPoint file name.")

# ================= SOCIAL LINKS =================

st.divider()

st.markdown('<div class="section-title">🌐 Connect & Explore</div>',
            unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "💻 GitHub Source Code",
        "https://github.com/muhammad-abdullah306/Customer-Sentiment-Analysis",
        use_container_width=True
    )

with col2:
    st.link_button(
        "🔗 LinkedIn Profile",
        "https://www.linkedin.com/in/muhammad-abdullah-908a80447/",
        use_container_width=True
    )

# ================= FOOTER =================

st.divider()

st.markdown("""
<div class="footer">
    <b>Customer Sentiment Analysis AI</b><br>
    Deep Learning Course Project | RNN & LSTM<br>
    Developed with Python, TensorFlow and Streamlit
</div>
""", unsafe_allow_html=True)
