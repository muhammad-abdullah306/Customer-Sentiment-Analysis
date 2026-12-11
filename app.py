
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
