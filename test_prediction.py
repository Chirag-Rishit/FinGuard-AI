
import pandas as pd
import requests

# Load original dataset
df = pd.read_csv("data/raw/creditcard.csv")

# Select one legitimate transaction
legit_transaction = (
    df[df["Class"] == 0]
    .iloc[0]
    .drop("Class")
    .to_dict()
)

# Send transaction to API
response = requests.post(
    "http://127.0.0.1:8000/api/v1/predict",
    json=legit_transaction
)

print("HTTP Status:", response.status_code)
print("Prediction Result:")
print(response.json())

print("Actual Label: LEGITIMATE")
