import os
from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

print("Welcome to the NeuralNine (c) Handwritten Digits Recognition v0.1")

# Decide if to load an existing model or to train a new one
train_new_model = True

if train_new_model:
    # Loading the MNIST data set with samples and splitting it
    mnist = tf.keras.datasets.mnist
    (X_train, y_train), (X_test, y_test) = mnist.load_data()

    # Normalizing the data (scale pixel values to [0, 1])
    X_train = X_train.astype("float32") / 255.0
    X_test = X_test.astype("float32") / 255.0

    # Create a neural network model
    # Add one flattened input layer for the pixels
    # Add two dense hidden layers
    # Add one dense output layer for the 10 digits
    model = tf.keras.models.Sequential()
    model.add(tf.keras.layers.Input(shape=(28, 28)))
    model.add(tf.keras.layers.Flatten())
    model.add(tf.keras.layers.Dense(units=128, activation="relu"))
    model.add(tf.keras.layers.Dense(units=128, activation="relu"))
    model.add(tf.keras.layers.Dense(units=10, activation="softmax"))

    # Compiling and optimizing model
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])

    # Training the model
    model.fit(X_train, y_train, epochs=3, validation_data=(X_test, y_test))

    # Evaluating the model
    val_loss, val_acc = model.evaluate(X_test, y_test, verbose=1)
    print("Test loss:", val_loss)
    print("Test accuracy:", val_acc)

    # Saving the model
    MODEL_PATH = Path("handwritten_digit_model.keras")
    model.save(MODEL_PATH)
    print("Saved model:", MODEL_PATH.resolve())
else:
    # Load the model
    MODEL_PATH = Path("handwritten_digit_model.keras")
    model = tf.keras.models.load_model(MODEL_PATH)

# Preprocess a custom digit image to match MNIST training scale
DIGITS_DIR = Path("digits")


def preprocess_digit(image_path):
    image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise FileNotFoundError(f"Could not load: {image_path}")
    image = cv2.resize(image, (28, 28), interpolation=cv2.INTER_AREA)
    image = cv2.bitwise_not(image)
    image = image.astype("float32") / 255.0
    return image


# Load custom images and predict them
image_number = 1
while os.path.isfile(f"digits/digit{image_number}.png"):
    try:
        image = preprocess_digit(f"digits/digit{image_number}.png")
        image_batch = np.expand_dims(image, axis=0)
        prediction = model.predict(image_batch, verbose=0)[0]
        predicted_digit = int(np.argmax(prediction))
        confidence = float(np.max(prediction))
        print(
            f"digit{image_number}.png | Predicted: {predicted_digit} | Confidence: {confidence:.2%}"
        )
        plt.imshow(image, cmap="gray")
        plt.title(f"Predicted digit: {predicted_digit}")
        plt.axis("off")
        plt.show()
        image_number += 1
    except Exception:
        print("Error reading image! Proceeding with next image...")
        image_number += 1
