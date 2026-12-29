from pathlib import Path
import joblib
import pandas as pd


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Saved model paths
MODEL_PATH = PROJECT_ROOT / "models" / "extra_trees_model.pkl"
FEATURE_PATH = PROJECT_ROOT / "models" / "model_features.pkl"


def load_model():
    """Load the trained Extra Trees model."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    return joblib.load(MODEL_PATH)


def load_features():
    """Load the feature names used during training."""
    if not FEATURE_PATH.exists():
        raise FileNotFoundError(f"Features not found: {FEATURE_PATH}")

    return joblib.load(FEATURE_PATH)


def predict_next_hour(input_data):
    """
    Predict next-hour electricity consumption.

    input_data: Dictionary containing all 20 trained features.
    Returns: Predicted consumption in kW.
    """

    model = load_model()
    features = load_features()

    input_df = pd.DataFrame([input_data])

    # Check for missing features
    missing_features = [
        feature for feature in features
        if feature not in input_df.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing required features: {missing_features}"
        )

    # Maintain the exact training feature order
    input_df = input_df[features]

    prediction = model.predict(input_df)

    return float(prediction[0])