# Handwritten Digit Classification using Machine Learning

## Project Overview

This repository contains four Machine Learning tasks completed during my Machine Learning Internship at SkillMe.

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
- Built an interactive handwritten digit recognition web application using Gradio.
- Loaded the trained MNIST model from Week 2.
- Added a sketchpad to draw handwritten digits.
- Added an image upload option for handwritten digit recognition.
- Created an image preprocessing function.
- Used OpenCV for blue-ink detection in uploaded images.
- Cropped, resized and normalized input images.
- Converted images into 28×28 pixel format.
- Displayed the top-3 digit predictions with confidence scores.
- Added error handling for empty and invalid inputs.
- Tested the application using self-written handwritten digits.

### Real-World Testing Results

| Metric | Result |
|---|---:|
| Total Handwritten Digits Tested | 20 |
| Correct Predictions | 13 |
| Incorrect Predictions | 7 |
| Accuracy | 65% |

The results show how a trained model performs on handwritten inputs.

## Week 4: Capstone – Add a Neural Network and Ship It

### Dataset
- MNIST Handwritten Digit Dataset.
- Training Images: 60,000
- Testing Images: 10,000
- Image Size: 28×28 pixels.

### Deep Learning Algorithm
- Convolutional Neural Network (CNN)

### CNN Architecture
- Conv2D Layer (32 filters, 3×3 kernel, ReLU activation).
- MaxPooling2D Layer (2×2).
- Conv2D Layer (64 filters, 3×3 kernel, ReLU activation).
- MaxPooling2D Layer (2×2).
- Flatten Layer.
- Dense Layer (64 neurons, ReLU activation).
- Output Layer (10 neurons, Softmax activation).

### Work Completed
- Enabled GPU acceleration in Google Colab.
- Loaded and preprocessed the MNIST dataset.
- Normalized pixel values between 0 and 1.
- Reshaped images for CNN input.
- Built and trained a CNN model for 5 epochs.
- Used validation_split of 0.1 during training.
- Visualized training and validation accuracy.
- Evaluated the CNN model on the MNIST test dataset.
- Compared CNN performance with the SVC model.
- Saved the trained CNN model as `digit_cnn.keras`.
- Integrated SVC and CNN into the Gradio application.
- Added a dropdown to switch between SVC and CNN.
- Tested both models using 20 manually drawn handwritten digits.
- Tested handwritten image uploads through the Gradio application.

### Model Performance Comparison

| Model | MNIST Test Accuracy |
|---|---:|
| SVC | 95.69% |
| CNN | 99.03% |

### Real-World Testing Results

Both models were tested on 20 manually drawn handwritten digits (0–9, two rounds).

| Metric | SVC | CNN |
|---|---:|---:|
| Total Samples | 20 | 20 |
| Correct Predictions | 15 | 20 |
| Incorrect Predictions | 5 | 0 |
| Real-World Accuracy | 75% | 100% |

### Final Results

The CNN model achieved higher accuracy than the SVC model on both the MNIST test dataset and the manually drawn handwritten digit samples.

### Saved Models
- `digit_model.joblib` – SVC Model
- `digit_cnn.keras` – CNN Model

### Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- TensorFlow / Keras
- OpenCV
- Gradio
- Joblib
- Google Colab

## Conclusion

Through this internship, I gained practical experience in Machine Learning, model evaluation, image preprocessing, Deep Learning, and web application development.

I worked with multiple classification algorithms, compared their performance, built an interactive handwritten digit recognition application, and improved the project by integrating a CNN model alongside SVC.


Author

Aman Pal

B.Tech CSE (AI & ML)
Galgotias University
