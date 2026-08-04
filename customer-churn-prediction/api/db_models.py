# Define the database table used to store predictions

from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func

from api.database import Base


class ChurnPrediction(Base):
    __tablename__ = "churn_predictions"

    id = Column(Integer, primary_key=True, index=True)

    gender = Column(String)
    SeniorCitizen = Column(Integer)
    tenure = Column(Integer)
    Contract = Column(String)
    InternetService = Column(String)
    PaymentMethod = Column(String)
    MonthlyCharges = Column(Float)
    TotalCharges = Column(Float)

    prediction = Column(Integer)
    label = Column(String)
    churn_probability = Column(Float)

    created_at = Column(DateTime(timezone=True), server_default=func.now())