# 📰 Fake News Detection System

A Machine Learning-based Fake News Detection application that classifies news articles as **Likely Fake** or **Likely Real** using Natural Language Processing (NLP) and TF-IDF.

## 🚀 Project Overview

The Fake News Detection System uses machine learning algorithms to identify patterns in news articles and predict whether an article resembles fake or real news based on its training data.

The project uses the ISOT Fake and Real News Dataset and a Passive Aggressive Classifier for prediction.

## ✨ Features

- Classifies news articles as Likely Fake or Likely Real.
- Text preprocessing and cleaning.
- TF-IDF feature extraction.
- Machine Learning-based classification.
- Interactive web interface built with Streamlit.
- Deployable using Streamlit Community Cloud.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Passive Aggressive Classifier | Classification model |
| Joblib | Saving and loading models |
| Streamlit | Web application |

## 📂 Project Structure

```text
fake-news-detection/
│
├── app.py
├── fake_news_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
└── README.md
```

## 📊 Dataset

**Dataset:** ISOT Fake and Real News Dataset

Source: [Kaggle - Fake and Real News Dataset](https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset)

The dataset contains two categories:
- Fake News
- Real News

The articles are combined, cleaned, and labeled before training the machine learning model.

## ⚙️ How It Works

1. **Data Collection:** Load fake and real news articles.
2. **Data Preprocessing:** Remove unnecessary symbols, URLs, and unwanted text.
3. **Feature Extraction:** Convert text into numerical features using TF-IDF.
4. **Model Training:** Train a Passive Aggressive Classifier.
5. **Model Saving:** Save the trained model and TF-IDF vectorizer using Joblib.
6. **Prediction:** Process new text and classify it using the trained model.
7. **Deployment:** Run the application using Streamlit.

## 💻 Installation and Setup

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/fake-news-detection.git
```

Navigate to the project directory:

```bash
cd fake-news-detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 🌐 Live Application

**Streamlit App:** Add your deployed Streamlit application URL here.

## 📈 Model Information

- Algorithm: Passive Aggressive Classifier
- Feature Extraction: TF-IDF Vectorizer
- Dataset: ISOT Fake and Real News Dataset

## ⚠️ Disclaimer

This application is an educational machine learning project. Its predictions are based on patterns learned from the training dataset. It does not independently verify facts or guarantee the authenticity of news articles.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/YOUR-USERNAME)

---

⭐ If you find this project interesting, consider giving the repository a star!
