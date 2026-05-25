import tensorflow as tf
import numpy as np
from preprocess import preprocess_image

model = tf.keras.models.load_model(
    "model/mnist_model.h5"
)

def predict_digit(image_path):

    processed = preprocess_image(image_path)

    prediction = model.predict(processed)

    digit = np.argmax(prediction)

    confidence = np.max(prediction)

    return digit, confidence