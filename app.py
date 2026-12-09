import gradio as gr
import numpy as np
import joblib
import os
from PIL import Image

if not os.path.exists("digit_model.joblib"):
    raise FileNotFoundError("digit_model.joblib not found. Please add the trained model file.")

model = joblib.load("digit_model.joblib")
print("Model loaded successfully!")


def preprocess(image):
    if image is None:
        raise ValueError("Please draw or upload a digit.")

    if isinstance(image, dict):
        image = image.get("composite")

    if image is None:
        raise ValueError("No image found.")

    image = Image.fromarray(np.array(image)).convert("L")
    image = image.resize((28, 28))

    image_array = np.array(image)

    if image_array.mean() > 127:
        image_array = 255 - image_array

    image_array = image_array / 255.0
    image_array = image_array.reshape(1, 784)

    return image_array


def predict_digit(image):
    try:
        processed_image = preprocess(image)
        probabilities = model.predict_proba(processed_image)[0]

        return {
            str(i): float(probabilities[i])
            for i in range(10)
        }

    except Exception as e:
        return {"Error": 1.0}


demo = gr.Interface(
    fn=predict_digit,
    inputs=gr.Sketchpad(
        image_mode="L",
        type="numpy",
        label="Draw a Digit (0-9)"
    ),
    outputs=gr.Label(num_top_classes=3, label="Predictions"),
    title="Handwritten Digit Recognition",
    description="Draw a handwritten digit and let the AI predict it."
)

if __name__ == "__main__":
    demo.launch()
