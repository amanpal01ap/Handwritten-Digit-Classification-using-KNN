# Handwritten Digit Classification using Machine Learning

## Project Overview

This repository contains two Machine Learning tasks completed during my Machine Learning Internship at SkillMe.

The project focuses on recognizing handwritten digits (0–9) using different Machine Learning algorithms and evaluating their performance.

## Week 1: Handwritten Digit Classification using KNN

### Dataset
Scikit-learn Digits Dataset (8×8 pixel images).

### Algorithm
- K-Nearest Neighbors (KNN)

### Work Completed
- Loaded and visualized handwritten digit images.
- Split the dataset into training and testing sets.
- Trained a KNN classifier.
- Compared different K values (1, 3, 5, 9).
- Evaluated model accuracy.

## Week 2: Compare Models and Learn from Mistakes

### Dataset
- Scikit-learn Digits Dataset (8×8 images).
- MNIST Dataset (28×28 images).

### Machine Learning Algorithms
- Logistic Regression
- K-Nearest Neighbors (KNN)
- Support Vector Classifier (SVC)
- Random Forest

### Work Completed
- Compared four ML models using 5-fold Cross Validation.
- Compared model performance using a bar chart.
- Applied StandardScaler using Pipeline.
- Generated a Confusion Matrix.
- Identified misclassified handwritten digits.
- Trained a model using 10,000 MNIST images.
- Saved the trained model using Joblib.

### Model Results

- MNIST Dataset Training Images: 8,000
- MNIST Dataset Testing Images: 2,000
- MNIST Test Accuracy: 95.3%
- Saved Model: `digit_model.joblib`

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Google Colab
- GitHub

## Repository Structure

```text
Handwritten-Digit-Classification-using-KNN/
│
├── README.md
├── Week1_Handwritten_Digit_Classification.ipynb
└── Week2_Compare_Models_and_Learn_from_Mistakes.ipynb
```

## Learning Outcomes

- Understanding Machine Learning classification.
- Comparing different classification algorithms.
- Learning Cross Validation.
- Understanding Feature Scaling.
- Evaluating models using Confusion Matrix.
- Working with the MNIST dataset.
- Saving and loading trained ML models.

## Internship

Machine Learning Internship – SkillMe

## Author

Aman Pal
