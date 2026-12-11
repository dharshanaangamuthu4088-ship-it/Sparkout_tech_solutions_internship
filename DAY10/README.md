# DAY 10 – Machine Learning II: Classification & Model Evaluation

## Objective
To understand classification algorithms, train multiple machine learning models, and evaluate their performance using different evaluation metrics.

## Dataset
**Iris Flower Dataset**

- Total records: 150
- Features: 4
- Target classes: Setosa, Versicolor, Virginica
- Dataset type: Balanced

## Concepts Covered
1. Classification
2. Logistic Regression
3. Decision Tree Classifier
4. Random Forest Classifier
5. K-Nearest Neighbours (KNN)
6. Train-Test Split
7. StandardScaler and Pipeline
8. Confusion Matrix
9. Accuracy, Precision, Recall and F1-score
10. Imbalanced Data
11. Cross-Validation
12. GridSearchCV
13. Model Saving using Joblib

## Implementation
- Loaded and explored the Iris dataset.
- Visualized flower measurements and species distribution.
- Separated input features (X) and target (y).
- Split the dataset into training and testing sets.
- Trained Logistic Regression, Decision Tree and Random Forest classifiers.
- Evaluated and compared models using Accuracy, Precision, Recall and F1-score.
- Generated a confusion matrix and classification report for the selected model.
- Performed five-fold cross-validation.
- Applied GridSearchCV for Random Forest hyperparameter tuning.
- Trained and evaluated a KNN classifier.
- Saved the selected trained model as `DAY11/model.joblib` for the next day's FastAPI implementation.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

## Files
- `classification.ipynb` – Classification implementation and evaluation.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.

## Outcome
Successfully trained and evaluated multiple classification algorithms, compared their performance, and saved the selected model for deployment in Day 11.
