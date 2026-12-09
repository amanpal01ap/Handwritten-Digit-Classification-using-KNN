# Handwritten Digit Classification using Machine Learning

## Project Overview

This repository contains three Machine Learning tasks completed during my Machine Learning Internship at SkillMe.

The project focuses on handwritten digit recognition (0–9), comparing different Machine Learning algorithms and building an interactive web application using Gradio.

## Week 1: Handwritten Digit Classification using KNN

### Dataset
- Scikit-learn Digits Dataset (8×8 pixel images).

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
- MNIST Training Images: 8,000
- MNIST Testing Images: 2,000
- MNIST Test Accuracy: 95.3%
- Saved Model: `digit_model.joblib`

## Week 3: Draw-a-Digit Web App with Gradio

### Work Completed
- Built an interactive handwritten digit recognition web app using Gradio.
- Used the trained MNIST model from Week 2.
- Created an image preprocessing function.
- Converted input images into grayscale and resized them to 28×28 pixels.
- Added top-3 digit predictions with confidence scores.
- Added error handling for invalid inputs.
- Tested the application using 20 self-written handwritten digits.

### Real-World Testing Results

| Metric | Result |
|---|---:|
| Total Handwritten Digits Tested | 20 |
| Correct Predictions | 13 |
| Incorrect Predictions | 7 |
| Accuracy | 65% |

The results show how a trained model performs on handwritten inputs created outside the original dataset.

### Technologies Used in Week 3
- Python
- Gradio
- NumPy
- Pillow
- Joblib

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Gradio
- Pillow
- Joblib
- Google Colab
- GitHub

## Repository Structure

```text
Handwritten-Digit-Classification-using-KNN/
│
├── README.md
├── Week1_Handwritten_Digit_Classification.ipynb
├── Week2_Compare_Models_and_Learn_from_Mistakes.ipynb
├── Week3_Draw_a_Digit_Web_App_with_Gradio.ipynb
├── digit_model.joblib
├── app.py
└── requirements.txt
```

## Learning Outcomes

- Understanding Machine Learning classification.
- Comparing different classification algorithms.
- Learning Cross Validation.
- Understanding Feature Scaling.
- Evaluating models using Confusion Matrix.
- Working with the MNIST dataset.
- Saving and loading trained ML models.
- Image preprocessing for real-world inputs.
- Building interactive applications using Gradio.
- Evaluating model performance on handwritten digits.

## Internship

Machine Learning Internship – SkillMe

## Author

Aman Pal
