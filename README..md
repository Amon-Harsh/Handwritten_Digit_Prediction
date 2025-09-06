# Handwritten Digit Prediction

---

This is a web application built using **Streamlit** that allows users to draw digits (0-9) on a canvas and predicts the digit using a **Convolutional Neural Network (CNN)** trained on the MNIST dataset.

---

## Features

- Interactive drawing canvas for digits.
- Real-time digit prediction using a pre-trained CNN model (`mnist_strong_cnn.h5`).
- Displays a bar chart showing prediction probabilities for all digits.
- Simple and user-friendly interface.

---

## Model Training

The CNN model is trained on the MNIST dataset of handwritten digits.

- 2 Convolutional layers followed by MaxPooling and Dropout.
- Flattened and connected to a Dense layer with 128 neurons.
- Output layer with 10 neurons (digits 0-9) using softmax activation.
- Optimizer: Adam
- Loss: Sparse Categorical Crossentropy
- Epochs: 30
- Batch size: 128

The trained model is saved as `mnist_strong_cnn.h5` and used in the Streamlit app.

---

## How It Works

1. User draws a digit on the canvas.
2. The canvas image is resized and normalized to match the input shape of the CNN model.
3. The pre-trained TensorFlow CNN model predicts the digit.
4. The predicted digit and probabilities are displayed on the interface.

---

## Tech Stack

- **Python**
- **Streamlit**
- **TensorFlow / Keras**
- **NumPy**
- **Pillow**
- **streamlit-drawable-canvas**

---

## Screenshots

Drawing a digit on the canvas:

![Drawing Digit](screenshots\interface_page-0001.jpg)

Prediction result with probabilities:

![Prediction Result](screenshots\prediction_page-0001.jpg)

---

Made by: **Amon Harsh**
