AI_Finance_Intelligence/
│
├── data/
│   │
│   ├── raw/
│   │   └── ai_finance_nlp_genai_dataset.csv
│   │
│   ├── processed/
│   │   └── cleaned_ai_finance_dataset.csv
│   │
│   └── external/
│       └── future_external_datasets.csv
│
│
├── notebooks/
│   │
│   ├── 01_eda.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_nlp_model.ipynb
│   ├── 05_forecasting_model.ipynb
│   ├── 06_recommendation_engine.ipynb
│   └── 07_genai_experiments.ipynb
│
│
├── src/
│   │
│   ├── data_preprocessing/
│   │   ├── clean_data.py
│   │   ├── text_preprocessing.py
│   │   └── feature_engineering.py
│   │
│   ├── models/
│   │   ├── expense_classifier.py
│   │   ├── savings_predictor.py
│   │   ├── forecasting_model.py
│   │   ├── fraud_detection.py
│   │   └── recommendation_engine.py
│   │
│   ├── nlp/
│   │   ├── vectorizer.py
│   │   ├── sentiment_analysis.py
│   │   ├── semantic_search.py
│   │   └── summarizer.py
│   │
│   ├── genai/
│   │   ├── chatbot.py
│   │   ├── rag_pipeline.py
│   │   ├── embeddings.py
│   │   └── llm_integration.py
│   │
│   ├── dashboard/
│   │   ├── app.py
│   │   ├── charts.py
│   │   └── insights.py
│   │
│   └── utils/
│       ├── helpers.py
│       ├── config.py
│       └── constants.py
│
│
├── models/
│   │
│   ├── trained_models/
│   │   ├── expense_classifier.pkl
│   │   ├── savings_model.pkl
│   │   └── forecasting_model.pkl
│   │
│   └── vectorizers/
│       └── tfidf_vectorizer.pkl
│
│
├── reports/
│   │
│   ├── figures/
│   ├── charts/
│   └── model_reports/
│
│
├── api/
│   │
│   ├── main.py
│   ├── routes.py
│   ├── schemas.py
│   └── prediction.py
│
│
├── frontend/
│   │
│   ├── streamlit_app.py
│   └── future_react_frontend/
│
│
├── tests/
│   │
│   ├── test_models.py
│   ├── test_api.py
│   └── test_preprocessing.py
│
│
├── deployment/
│   │
│   ├── Dockerfile
│   ├── requirements.txt
│   └── docker-compose.yml
│
│
├── .gitignore
├── README.md
└── requirements.txt



