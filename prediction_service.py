
import os
import joblib
import pandas as pd

# Locate the project root
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../..")
)

MODEL_PATH = os.path.join(
    BASE_DIR, "artifacts", "finguard_xgb.joblib"
)

# Load the saved model package
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

model_package = joblib.load(MODEL_PATH)

model = model_package["model"]
scaler = model_package["scaler"]

FRAUD_THRESHOLD = model_package["fraud_threshold"]
HIGH_RISK_THRESHOLD = model_package["high_risk_threshold"]
FEATURES = model_package["features"]


def predict_transaction(transaction: dict):

    # Convert incoming transaction into a DataFrame
    input_df = pd.DataFrame([transaction])

    # Ensure exact training feature order
    input_df = input_df.reindex(columns=FEATURES)

    # Validate missing features
    if input_df.isnull().any().any():
        raise ValueError(
            "Transaction contains missing or invalid features."
        )

    # Apply the same fitted scaler used during training
    input_df[["Time", "Amount"]] = scaler.transform(
        input_df[["Time", "Amount"]]
    )

    # Predict fraud score
    fraud_score = float(
        model.predict_proba(input_df)[0][1]
    )

    # Determine risk category
    if fraud_score >= HIGH_RISK_THRESHOLD:
        risk_level = "HIGH"
        recommendation = "High-confidence fraud alert"

    elif fraud_score >= FRAUD_THRESHOLD:
        risk_level = "REVIEW"
        recommendation = "Manual review recommended"

    else:
        risk_level = "LOW"
        recommendation = "No immediate fraud alert"

    return {
        "fraud_score": round(fraud_score, 6),
        "risk_level": risk_level,
        "recommendation": recommendation
    }
