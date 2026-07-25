"""
Solar Vision AI — Model Inference Engine
Handles model loading (cached), image preprocessing, and prediction.
"""
import os
import numpy as np
from PIL import Image
import streamlit as st

from config import MODEL_PATH, IMG_SIZE, CLASSES, CONFIDENCE_THRESH


@st.cache_resource(show_spinner=False)
def load_model():
    """Load the EfficientNetB0 model once and cache it for the session."""
    import keras
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Model not found at: {MODEL_PATH}\n"
            "Please ensure 'trained_effnet_finetune.h5' is in the Code/ directory."
        )
    model = keras.models.load_model(MODEL_PATH)
    return model


def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Resize and preprocess a PIL Image for EfficientNetB0.
    EfficientNet expects pixel values in [0, 255] passed through preprocess_input()
    which scales them to [-1, 1].
    """
    from keras.applications.efficientnet import preprocess_input
    img = image.convert("RGB").resize(IMG_SIZE)
    arr = np.array(img, dtype=np.float32)
    arr = np.expand_dims(arr, axis=0)          # (1, 224, 224, 3)
    arr = preprocess_input(arr)                 # EfficientNet normalisation
    return arr


def predict(image: Image.Image, model) -> dict:
    """
    Run inference on a PIL Image.

    Returns:
        dict with keys:
            label        – predicted class name (str)
            confidence   – top-1 confidence (float 0-1)
            is_uncertain – bool, True when confidence < CONFIDENCE_THRESH
            all_probs    – list of (class_name, probability) tuples sorted desc
    """
    arr  = preprocess_image(image)
    probs = model.predict(arr, verbose=0)[0]    # shape: (num_classes,)

    top_idx    = int(np.argmax(probs))
    confidence = float(probs[top_idx])
    label      = CLASSES[top_idx]

    # Sort all classes by probability descending
    all_probs = sorted(
        zip(CLASSES, probs.tolist()),
        key=lambda x: x[1],
        reverse=True,
    )

    return {
        "label":        label,
        "confidence":   confidence,
        "is_uncertain": confidence < CONFIDENCE_THRESH,
        "all_probs":    all_probs,
    }
