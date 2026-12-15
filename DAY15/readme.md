# Student Help AI Assistant

An AI-powered student support application that combines Retrieval-Augmented Generation (RAG) with Machine Learning to answer college-related questions and predict student academic performance.

## Features

- **AI College Chatbot:** Answers student questions using college documents.
- **Source References:** Displays the documents used to generate answers.
- **Student Performance Prediction:** Predicts an estimated score based on study hours using Linear Regression.
- **Chat History:** Stores previous conversations using SQLite.
- **REST API:** Built using FastAPI.
- **Interactive Web Interface:** Chat, prediction and history features in one interface.
- **API Testing:** Automated tests using Pytest.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- Sentence Transformers
- RAG
- NumPy and Pandas
- Scikit-learn
- SQLite
- HTML, CSS and JavaScript
- Pytest

## Project Structure

```text
DAY15/
├── documents/
├── models/
│   └── linear_regression_model.joblib
├── routers/
│   ├── chat.py
│   ├── predict.py
│   └── history.py
├── services/
│   ├── llm_service.py
│   ├── ml.py
│   ├── rag_service.py
│   ├── semantic_retriever.py
│   └── other RAG modules
├── static/
│   └── index.html
├── tests/
│   └── test_api.py
├── db.py
├── main.py
├── schemas.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/dharshanaangamuthu4088-ship-it/Sparkout_tech_solutions_internship.git
cd Sparkout_tech_solutions_internship/DAY15
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

The current application reads `GEMINI_API_KEY` from `DAY13/.env`.

Create the file `DAY13/.env` in the repository root and add:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your actual API key to GitHub.

### 5. Run the application

From the `DAY15` directory:

```bash
uvicorn main:app --reload
```

Open the application:

http://127.0.0.1:8000/

API documentation:

http://127.0.0.1:800