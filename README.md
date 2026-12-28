# 📈 IPO Market Intelligence Platform

An AI-powered IPO Market Intelligence platform designed to analyze IPO performance, predict listing gains, evaluate investor sentiment, and generate data-driven insights using Machine Learning and analytics.

## 🎯 Project Overview

The project combines historical IPO data, market indicators, Grey Market Premium (GMP), news sentiment, and investor behaviour to provide insights into IPO performance.

It uses a Hybrid Random Forest model for prediction and Explainable AI techniques to understand the factors influencing model outputs.

## ✨ Key Features

- **IPO Data Analysis:** Collection, cleaning, preprocessing and exploratory data analysis.
- **IPO Prediction:** Machine Learning-based prediction of IPO listing gains.
- **Hybrid Random Forest:** Predictive modelling using a hybrid Random Forest approach.
- **News Sentiment Analysis:** Financial news sentiment analysis using FinBERT.
- **Social Sentiment Analysis:** Analysis of social sentiment indicators.
- **Dynamic Investor Confidence Index (ICI):** Combines multiple market and sentiment indicators.
- **GMP Analytics:** Analysis and comparison of Grey Market Premium trends.
- **Investor Behaviour Analytics:** Analysis of investor participation and behaviour.
- **Explainable AI:** SHAP-based feature importance and model interpretation.
- **Interactive Dashboard:** Streamlit-based interface for IPO analytics and predictions.
- **Recommendation Engine:** Provides analytical IPO recommendations based on project-defined criteria.

## 🏗️ System Architecture

The project follows these major stages:

1. **Data Collection:** Gather historical IPO, GMP, news and social sentiment data.
2. **Data Preprocessing:** Clean, transform and prepare datasets.
3. **Exploratory Data Analysis:** Identify patterns, trends and relationships.
4. **Sentiment Analysis:** Extract insights from financial news and social data.
5. **Feature Engineering:** Prepare relevant indicators for model training.
6. **Machine Learning:** Train and evaluate the Hybrid Random Forest model.
7. **Explainable AI:** Interpret predictions using SHAP.
8. **Dashboard Development:** Present analytics, predictions and insights through Streamlit.

## 🛠️ Technologies Used

- **Programming:** Python
- **Machine Learning:** Scikit-learn, Random Forest, XGBoost
- **Deep Learning:** TensorFlow, PyTorch
- **NLP:** Transformers, FinBERT
- **Explainable AI:** SHAP
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Dashboard:** Streamlit
- **Data Storage:** CSV, JSON, Excel
- **Development:** Jupyter Notebook

## 📂 Project Structure

```text
IPO-Market-Intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── hybrid_rf.pkl
│   ├── hybrid_rf_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   ├── 01_Data_Collection.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_News_Sentiment.ipynb
│   ├── 05_Social_Sentiment.ipynb
│   ├── 06_Investor_Confidence_Index.ipynb
│   ├── 07_ML_Prediction.ipynb
│   ├── 09_Explainable_AI_SHAP.ipynb
│   └── other research notebooks
│
├── streamlit_app/
│   ├── app.py
│   ├── core/
│   ├── dashboard/
│   ├── pages/
│   └── other modules
│
├── 5_Recommendation_Engine.py
├── 00_Project_Setup.ipynb.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/rakshitha-dokuru/ipo-market-intelligence.git
```

### 2. Navigate to the project directory

```bash
cd ipo-market-intelligence
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run streamlit_app/app.py
```

### 5. Open the application

Streamlit will provide a local URL in your terminal. Open it in your browser.

## 📊 Model and Analytics

The project includes:

- Hybrid Random Forest prediction model.
- Model evaluation and performance analysis.
- SHAP-based explainability.
- GMP benchmark analysis.
- Dynamic Investor Confidence Index.
- News and social sentiment analysis.

## 🔬 Research Focus

This project explores how machine learning, sentiment analysis and market indicators can be combined to support IPO performance analysis and investor decision-making.

## ⚠️ Disclaimer

This project is developed for academic and research purposes. Its predictions and recommendations are analytical outputs and should not be treated as financial advice.

## 👩‍💻 Author

**Rakshitha Dokuru**

GitHub: [rakshitha-dokuru](https://github.com/rakshitha-dokuru)
