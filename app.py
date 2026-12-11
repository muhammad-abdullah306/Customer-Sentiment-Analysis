
import json
import pickle
from pathlib import Path

import numpy as np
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

# ================= CUSTOM CSS =================

st.markdown("""
<style>
.stApp {
    background: #f4f7fb;
}
.main-title {
    background: linear-gradient(120deg, #102a43, #176b87);
    padding: 30px;
    border-radius: 15px;
    color: white;
    text-align: center;
}
.main-title h1 {
    color: white;
}
.main-title p {
    color: #e5f3fa;
}
.result-card {
    background: white;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #dce5ed;
}
.positive {
    color: #138a52;
    font-size: 32px;
    font-weight: bold;
}
.negative {
    color: #d64545;
    font-size: 32px;
    font-weight: bold;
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

# ================= HEADER =================

st.markdown("""
<div class="main-title">
    <h1>🛍️ Customer Review Sentiment Analysis</h1>
    <p>Deep Learning Based Sentiment Classification Using RNN & LSTM</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ================= MODEL SELECTION =================

left, right = st.columns([2, 1])

with left:
    st.subheader("Enter Customer Review")

    review = st.text_area(
        "Write your product review:",
        placeholder="I absolutely love this dress. It is beautiful and comfortable.",
        height=160
    )

with right:
    st.subheader("Model Selection")

    model_name = st.selectbox(
        "Choose Deep Learning Model",
        ["LSTM", "Basic RNN"]
    )

    st.info("LSTM is the best performing model in this project.")

# ================= PREDICTION =================

if st.button("🔍 Analyze Sentiment", type="primary",
             use_container_width=True):

    if not review.strip():
        st.warning("Please enter a customer review.")

    else:

        selected_model = (
            lstm_model if model_name == "LSTM"
            else rnn_model
        )

        max_length = int(config.get("max_length", 100))

        # Convert text into sequence
        sequence = tokenizer.texts_to_sequences([review])

        padded = pad_sequences(
            sequence,
            maxlen=max_length,
            padding="post",
            truncating="post"
        )

        # Model prediction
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

        # Display result
        st.divider()
        st.subheader("Prediction Result")

        st.markdown(
            f"""
            <div class="result-card">
                <div class="{result_class}">
                    {emoji} {sentiment}
                </div>
                <h3>Confidence: {confidence:.2f}%</h3>
                <p>Selected Model: {model_name}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(float(confidence / 100))

        with st.expander("Prediction Details"):
            st.write(f"Positive Probability: {probability * 100:.2f}%")
            st.write(f"Negative Probability: {(1-probability) * 100:.2f}%")
            st.write(f"Decision Threshold: {threshold}")

# ================= PROJECT INFORMATION =================

st.divider()

st.subheader("Project Information")

c1, c2, c3 = st.columns(3)

c1.metric("Best Model", "LSTM")
c2.metric("LSTM Accuracy", "92.73%")
c3.metric("LSTM Macro F1", "83.63%")

st.markdown("""
### About This Project

This application analyzes customer reviews using
Deep Learning models.

**Models Used:**
- Basic Recurrent Neural Network (RNN)
- Long Short-Term Memory (LSTM)

**Dataset:** Women's Clothing E-Commerce Reviews

**Objective:** Classify customer reviews into Positive and Negative sentiments.
""")

st.caption("Customer Review Sentiment Analysis | Deep Learning Project")


# ================= PROJECT RESOURCES =================

st.divider()

st.header("📚 Project Resources")

st.write(
    "Explore the dataset, source code, trained models, "
    "project report, and presentation for Customer Sentiment Analysis."
)

st.markdown("---")

st.subheader("📊 Dataset & Code Details")

st.markdown("""
- **Dataset:** Women's Clothing E-Commerce Reviews
- **Models:** Basic RNN and LSTM
- **Task:** Positive and Negative Sentiment Classification
- **Framework:** TensorFlow, Keras and Streamlit
""")

st.markdown("---")

st.subheader("🤖 Model Predictions / Demonstration")

st.write(
    "Enter a customer review above, select RNN or LSTM, "
    "and click Analyze Sentiment to test the trained model."
)

st.markdown("---")

st.subheader("📄 Project Report")

st.info("Project report link will be added soon.")

st.markdown("---")

st.subheader("🎥 Presentation & YouTube Video")

st.info("Presentation and YouTube demonstration links will be added soon.")

st.markdown("---")

st.subheader("🌐 GitHub & LinkedIn")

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

st.divider()

st.caption(
    "Customer Sentiment Analysis | Deep Learning Project"
)

