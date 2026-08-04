# Import FastAPI tools

from fastapi import FastAPI, HTTPException

# Import request schema and prediction function

from api.schemas import CustomerData
from api.model import predict_churn

# Import database tools and table model

from api.database import engine, Base, SessionLocal
from api import db_models
from api.db_models import ChurnPrediction


# Create database tables if they do not already exist

Base.metadata.create_all(bind=engine)


# Create the FastAPI application

app = FastAPI(
    title="Customer Churn Prediction API",
    version="1.0"
)


@app.get("/")
def home():
    # Return a simple welcome message
    return {
        "message": "Customer Churn Prediction API is running"
    }


@app.get("/health")
def health_check():
    # Return API health status

    return {
        "status": "healthy"
    }


@app.post("/predict")
def predict(customer: CustomerData):
    # Convert request data to a dictionary

    customer_dict = customer.dict()

    # Predict customer churn

    prediction, probability = predict_churn(customer_dict)

    label = "Churn" if prediction == 1 else "No Churn"

    # Open a database session

    db = SessionLocal()

    # Create a prediction record

    prediction_record = ChurnPrediction(
        gender=customer.gender,
        SeniorCitizen=customer.SeniorCitizen,
        tenure=customer.tenure,
        Contract=customer.Contract,
        InternetService=customer.InternetService,
        PaymentMethod=customer.PaymentMethod,
        MonthlyCharges=customer.MonthlyCharges,
        TotalCharges=customer.TotalCharges,
        prediction=int(prediction),
        label=label,
        churn_probability=round(float(probability), 4)
    )

    # Save the prediction

    db.add(prediction_record)
    db.commit()
    db.refresh(prediction_record)

    # Close the session

    db.close()

    # Return the prediction

    return {
        "id": prediction_record.id,
        "prediction": int(prediction),
        "label": label,
        "churn_probability": round(float(probability), 4)
    }


@app.get("/predictions")
def get_predictions():
    # Open a database session

    db = SessionLocal()

    # Retrieve all predictions

    predictions = db.query(ChurnPrediction).all()

    # Close the session

    db.close()

    return predictions


@app.get("/predictions/{prediction_id}")
def get_prediction(prediction_id: int):
    # Open a database session

    db = SessionLocal()

    # Retrieve the prediction

    prediction = db.query(ChurnPrediction).filter(
        ChurnPrediction.id == prediction_id
    ).first()

    # Close the session

    db.close()

    # Handle prediction not found

    if prediction is None:
        raise HTTPException(
            status_code=404,
            detail="Prediction not found"
        )

    return prediction


@app.delete("/predictions/{prediction_id}")
def delete_prediction(prediction_id: int):
    # Open a database session

    db = SessionLocal()

    # Retrieve the prediction

    prediction = db.query(ChurnPrediction).filter(
        ChurnPrediction.id == prediction_id
    ).first()

    # Handle prediction not found

    if prediction is None:
        db.close()

        raise HTTPException(
            status_code=404,
            detail="Prediction not found"
        )

    # Delete the prediction

    db.delete(prediction)
    db.commit()

    # Close the session

    db.close()

    return {
        "message": f"Prediction with ID {prediction_id} deleted successfully"
    }