# DAY 12 – NLP Basics & Text Classification

## Project: SMS Spam Classification using Machine Learning

### 1. Objective
To understand Natural Language Processing (NLP), perform text preprocessing, convert text into numerical features using TF-IDF, and build a machine learning model to classify SMS messages as spam or ham.

### 2. Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Logistic Regression
- FastAPI
- Joblib
- Jupyter Notebook

### 3. Dataset
Used the SMS Spam Collection dataset from the UCI Machine Learning Repository.

The dataset contains SMS messages labelled as:
- Ham – Normal messages
- Spam – Unwanted or promotional messages

Dataset source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

### 4. Implementation
- Loaded and explored the SMS dataset.
- Performed text cleaning, including lowercasing and punctuation removal.
- Implemented tokenization and stop-word removal.
- Explored Bag of Words and TF-IDF.
- Split the dataset into training and testing sets.
- Trained Multinomial Naive Bayes and Logistic Regression models.
- Evaluated the classifiers using accuracy, precision, recall, F1-score and confusion matrix.
- Compared both models.
- Saved the trained Naive Bayes model using Joblib.

### 5. Model Deployment
Developed a FastAPI application to serve the trained model.

**API Endpoints:**
- GET `/` – Checks whether the application is running.
- GET `/health` – Checks model availability.
- POST `/classify-text` – Classifies an incoming text message as spam or ham.

### 6. Running the Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### 7. Learning Outcomes
- Understood fundamental NLP concepts.
- Learned text preprocessing and tokenization.
- Understood Bag of Words and TF-IDF.
- Built text classification models.
- Evaluated model performance.
- Learned to deploy a machine learning model using FastAPI.
