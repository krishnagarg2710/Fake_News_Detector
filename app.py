import streamlit as st
import joblib
import re

# Page configuration
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# Load trained model and vectorizer
@st.cache_resource
def load_models():
    model = joblib.load("fake_news_model.pkl")
    vectorizer = joblib.load("tfidf_vectorizer.pkl")
    return model, vectorizer

model, vectorizer = load_models()


# Text cleaning function
def clean_news(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Prediction function
def predict_news(news):
    cleaned_news = clean_news(news)
    vectorized_news = vectorizer.transform([cleaned_news])
    prediction = model.predict(vectorized_news)[0]

    if prediction == 0:
        return "Likely Fake News"
    else:
        return "Likely Real News"


# Application interface
st.title("📰 Fake News Detection System")

st.write(
    "Enter a news article below to classify it using "
    "our Machine Learning model."
)

news_input = st.text_area(
    "Paste your news article here:",
    height=200,
    placeholder="Enter news headline or article..."
)

if st.button("Detect News", type="primary"):
    if news_input.strip():
        result = predict_news(news_input)

        if result == "Likely Fake News":
            st.error("⚠️ " + result)
        else:
            st.success("✅ " + result)
    else:
        st.warning("Please enter some news text.")

st.divider()

st.caption(
    "Disclaimer: This model identifies patterns learned from its "
    "training dataset. It does not independently fact-check news."
)
