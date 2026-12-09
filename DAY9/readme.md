# Day 9 – Machine Learning I: Regression with Scikit-learn

## Project Overview
This project implements a Student Marks Prediction System using Linear Regression. The model predicts a student's final score based on the number of study hours.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Concepts Covered
- Features and target variables
- Training and testing data split
- Linear Regression
- Polynomial Regression
- Model training using `fit()`
- Prediction using `predict()`
- MAE, MSE, RMSE and R-squared
- Baseline model comparison
- Overfitting and underfitting

## Implementation
1. Created and explored the student dataset.
2. Separated input features and target values.
3. Split the dataset into training and testing sets.
4. Trained a Linear Regression model.
5. Predicted student scores.
6. Evaluated the model using regression metrics.
7. Compared the model with a mean prediction baseline.
8. Visualized actual and predicted scores.
9. Explored Polynomial Regression.

## Project Structure
```text
DAY9/
├── regression.ipynb
├── requirements.txt
└── README.md
```

## How to Run
```bash
pip install -r requirements.txt
jupyter notebook
```

Open `regression.ipynb` and run all cells.

## Outcome
Successfully implemented a regression model to predict student scores and evaluated its performance against a simple baseline model.

## Conclusion
This project provided practical experience in building, training, testing and evaluating regression models using Scikit-learn.