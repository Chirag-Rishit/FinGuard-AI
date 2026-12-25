
import requests
import pandas as pd

# Load original dataset
df = pd.read_csv("data/raw/creditcard.csv")

# Select an actual fraud transaction
fraud_transaction = df[df["Class"] == 1].iloc[0]

# Remove target column
transaction_data = fraud_transaction.drop("Class").to_dict()

# Send transaction to FastAPI
response = requests.post(
    "http://127.0.0.1:8000/api/v1/predict",
    json=transaction_data
)

print("HTTP Status:", response.status_code)
print("Prediction Result:")
print(response.json())

print("Actual Label: FRAUD")
