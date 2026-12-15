# Student Help AI Assistant

An AI-powered student assistance system that combines Retrieval-Augmented Generation (RAG) and Machine Learning to answer college-related questions and estimate student academic performance.

## Live Project

- **Live Application:** https://student-help-ai-assistant.onrender.com
- **API Documentation:** https://student-help-ai-assistant.onrender.com/docs
- **GitHub Repository:** https://github.com/dharshanaangamuthu4088-ship-it/Sparkout_tech_solutions_internship

## Project Overview

Student Help AI Assistant is a web-based application designed to help students access college information and receive basic academic performance predictions.

The application combines two AI functionalities:

1. **RAG-Based College Assistant:** Answers student questions using college documents and provides relevant source references.
2. **Machine Learning Prediction:** Estimates a student's final score based on the number of study hours.

The application is developed using FastAPI, Python, Scikit-learn, SQLite, and Gemini API.

## Features

### 1. AI-Powered College Chatbot
- Answers college-related questions using uploaded knowledge documents.
- Supports text, PDF, and Markdown document processing.
- Splits documents into smaller chunks.
- Uses lightweight text vectorization and cosine similarity for retrieval.
- Generates context-based answers using the Gemini API.
- Displays relevant document sources.
- Handles questions that cannot be answered from available documents.

### 2. Student Performance Prediction
- Uses a trained Linear Regression model.
- Accepts study hours as input.
- Predicts an estimated final score.
- Loads the saved model using Joblib.

### 3. Chat History Management
- Stores conversations in an SQLite database.
- Saves user questions, chatbot answers, sources, and timestamps.
- Provides an API to retrieve previous conversations.

### 4. Web Interface
- Simple interactive chat interface.
- Chat message bubbles.
- Loading indicator while generating answers.
- Error handling.
- Student score prediction form.
- Chat history display.

### 5. REST API
- Developed using FastAPI.
- Automatic Swagger API documentation.
- Request validation using Pydantic.
- Automated API testing using Pytest.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Machine Learning | Scikit-learn |
| ML Algorithm | Linear Regression |
| Model Storage | Joblib |
| RAG | Retrieval-Augmented Generation |
| Text Vectorization | HashingVectorizer |
| Similarity Measurement | Cosine Similarity |
| LLM | Google Gemini API |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Pytest, HTTPX |
| Deployment | Render |
| Version Control | Git and GitHub |

## Project Architecture

```text
                 Student
                    |
                    v
             Web Interface
                    |
                    v
               FastAPI
                    |
          +---------+---------+
          |                   |
          v                   v
      Chat Router        Predict Router
          |                   |
          v                   v
      RAG Service        ML Service
          |                   |
          v                   v
   Document Retrieval   Linear Regression
          |
          v
   HashingVectorizer
          |
          v
   Cosine Similarity
          |
          v
   Relevant Documents
          |
          v
      Gemini API
          |
          v
    Generated Answer
          |
          v
     SQLite Database
          |
          v
       Chat History
```

## RAG Workflow

1. Load college documents from the documents directory.
2. Extract text from supported document formats.
3. Divide the extracted text into smaller chunks.
4. Convert document chunks into numerical vectors using HashingVectorizer.
5. Convert the user's question into a vector.
6. Calculate cosine similarity between the question and document chunks.
7. Retrieve the most relevant document chunks.
8. Pass the retrieved context to the Gemini API.
9. Generate a context-based response.
10. Return the answer along with its source documents.

## Machine Learning Workflow

1. Load the student performance dataset.
2. Use study hours as the input feature.
3. Use final score as the target variable.
4. Train a Linear Regression model.
5. Save the trained model using Joblib.
6. Load the saved model through the ML service.
7. Accept study hours through the prediction API.
8. Return the estimated final score.

## Project Structure

```text
DAY15/
│
├── documents/
│   ├── attendance_rules.txt
│   ├── college_rules.txt
│   └── exam_rules.md
│
├── models/
│   └── linear_regression_model.joblib
│
├── routers/
│   ├── chat.py
│   ├── history.py
│   └── predict.py
│
├── services/
│   ├── document_loader.py
│   ├── embedding_service.py
│   ├── knowledge_base.py
│   ├── llm_service.py
│   ├── rag_service.py
│   ├── semantic_retriever.py
│   ├── similarity.py
│   ├── ml.py
│   └── text_chunker.py
│
├── static/
│   └── index.html
│
├── tests/
│   └── test_api.py
│
├── db.py
├── main.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
└── readme.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/dharshanaangamuthu4088-ship-it/Sparkout_tech_solutions_internship.git
```

### 2. Navigate to DAY15

```bash
cd Sparkout_tech_solutions_internship/DAY15
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

Never upload your actual `.env` file to GitHub.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

### 8. Access the Application

- Web Interface: http://127.0.0.1:8000/
- Swagger Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application status |
| POST | `/chat/` | Answers college-related questions |
| POST | `/predict/` | Predicts student final score |
| GET | `/history/` | Retrieves previous conversations |

### Example: Chat API

**Request:**

```json
{
  "message": "What is the minimum attendance required?"
}
```

**Response:**

```json
{
  "message": "What is the minimum attendance required?",
  "answer": "Students must maintain at least 75% attendance to be eligible for semester examinations.",
  "sources": [
    "attendance_rules.txt"
  ]
}
```

### Example: Prediction API

**Request:**

```json
{
  "study_hours": 7
}
```

**Response:**

```json
{
  "study_hours": 7,
  "predicted_score": 74.54
}
```

*Prediction values are illustrative and depend on the trained model.*

## Database

SQLite is used to store chatbot conversation history.

The database stores:
- User messages
- Generated answers
- Retrieved document sources
- Conversation timestamps

The history API allows users to retrieve stored conversations.

## Testing

Automated API tests are implemented using Pytest and HTTPX.

### Run Tests

```bash
python -m pytest tests/test_api.py -v
```

### Test Results

**5 tests passed successfully.**

Test cases include:

- Health endpoint validation.
- Student score prediction.
- Chat endpoint functionality.
- Chat history retrieval.
- Invalid prediction input validation.

## Deployment

The application is deployed using Render.

**Deployment URL:**

https://student-help-ai-assistant.onrender.com

**Swagger Documentation:**

https://student-help-ai-assistant.onrender.com/docs

### Deployment Configuration

- Root Directory: `DAY15`
- Build Command: `pip install -r requirements.txt`
- Start Command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

- Environment Variable: `GEMINI_API_KEY`

## Limitations

- The ML model uses a small synthetic dataset and is intended for educational demonstration, not real-world academic evaluation.
- The prediction model may produce scores outside the 0–100 range because Linear Regression does not automatically enforce score limits.
- Chatbot answer quality depends on document relevance and the Gemini API.
- Render free instances may spin down after inactivity, causing initial request delays.
- SQLite data stored on a free Render instance may be lost after restarts or redeployments because the filesystem is ephemeral.

## Future Enhancements

- Add more college documents and knowledge sources.
- Improve document retrieval and answer relevance.
- Use a larger, real-world student performance dataset.
- Improve prediction validation and score constraints.
- Add student authentication and personalized chat history.
- Integrate persistent cloud database storage.
- Improve the user interface and mobile responsiveness.

## Conclusion

Student Help AI Assistant demonstrates the integration of Retrieval-Augmented Generation, Machine Learning, REST API development, database management, and cloud deployment in a single application.

The project provides a practical example of how AI technologies can be combined to build useful student-support applications.

---

**Developed as part of the 15-Day Python and AI/ML Internship Project.**