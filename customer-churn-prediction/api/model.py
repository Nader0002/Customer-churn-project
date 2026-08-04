# Load the trained model and preprocessor

import joblib
import pandas as pd


model = joblib.load("models/churn_model.pkl")
preprocessor = joblib.load("models/preprocessor.pkl")


def predict_churn(customer_data: dict):
    # Convert input data into a DataFrame

    input_df = pd.DataFrame([customer_data])

    # Apply the same preprocessing used during training

    input_processed = preprocessor.transform(input_df)

    # Predict churn class and probability

    prediction = model.predict(input_processed)[0]
    probability = model.predict_proba(input_processed)[0][1]

    return prediction, probability