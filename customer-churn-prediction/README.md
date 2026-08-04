# Customer Churn Prediction API

An end-to-end Machine Learning project that predicts whether a customer is likely to churn. The project includes data preprocessing, model training, evaluation, deployment with FastAPI, PostgreSQL integration, and Docker containerization.

---

# Project Overview

Customer churn is one of the biggest challenges for subscription-based businesses.

This project predicts whether a customer is likely to leave the company based on their demographic information and subscribed services.

The complete workflow includes:

- Exploratory Data Analysis (EDA)
- Data Cleaning
- Feature Engineering
- Data Preprocessing
- Model Training
- Model Evaluation
- Model Selection
- Model Persistence with Joblib
- REST API using FastAPI
- PostgreSQL Integration
- Docker Deployment

---

# Technologies Used

## Programming Language

- Python

## Machine Learning

- Scikit-Learn
- XGBoost
- Joblib

## Data Analysis

- Pandas
- NumPy
- Matplotlib
- Seaborn

## Backend

- FastAPI
- Pydantic

## Database

- PostgreSQL
- SQLAlchemy

## DevOps

- Docker
- Docker Compose

---

# Machine Learning Models

The following classification algorithms were trained and compared:

- Logistic Regression
- Random Forest
- XGBoost
- Support Vector Machine (SVM)

The final deployed model is:

**Logistic Regression**

---

# Project Structure

```
customer-churn-prediction/
│
├── api/
│   ├── main.py
│   ├── model.py
│   ├── schemas.py
│   ├── database.py
│   └── db_models.py
│
├── models/
│   ├── logistic_model.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│   └── Customer_Churn_Prediction.ipynb
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# Machine Learning Workflow

```
Dataset

↓

Exploratory Data Analysis

↓

Data Cleaning

↓

Feature Engineering

↓

Preprocessing Pipeline

↓

Train/Test Split

↓

Model Training

↓

Model Evaluation

↓

Model Selection

↓

Save Model

↓

FastAPI Deployment

↓

PostgreSQL Storage

↓

Docker Deployment
```

---

# REST API Endpoints

## Home

```
GET /
```

Returns a welcome message.

---

## Health Check

```
GET /health
```

Returns the API status.

---

## Predict Customer Churn

```
POST /predict
```

Predicts customer churn and automatically stores the prediction in PostgreSQL.

Example response:

```json
{
    "id": 1,
    "prediction": 1,
    "label": "Churn",
    "churn_probability": 0.695
}
```

---

## Retrieve All Predictions

```
GET /predictions
```

Returns every prediction stored in PostgreSQL.

---

## Retrieve One Prediction

```
GET /predictions/{id}
```

Returns a prediction by its ID.

---

## Delete Prediction

```
DELETE /predictions/{id}
```

Deletes a prediction from PostgreSQL.

---

# PostgreSQL Integration

Every prediction made through the API is automatically saved into PostgreSQL.

Stored information includes:

- Customer Information
- Prediction
- Prediction Label
- Churn Probability
- Timestamp

---

# Docker

The application is fully containerized.

Services:

- FastAPI
- PostgreSQL

Run the project with:

```bash
docker compose up --build
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

# Environment Variables

The application uses a `.env` file for configuration.

Example:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=db
DB_PORT=5432
DB_NAME=churn_db
```

---

# Model Performance

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|--------|----------|-----------|--------|----------|---------|
| Logistic Regression | 0.8045 | 0.6495 | 0.5749 | 0.6099 | 0.8359 |
| Random Forest | 0.7861 | 0.6197 | 0.5053 | 0.5567 | 0.8155 |
| XGBoost | 0.7690 | 0.5710 | 0.5267 | 0.5480 | 0.8119 |
| SVM | 0.7939 | 0.6458 | 0.4973 | 0.5619 | 0.7842 |

---

# Future Improvements

- Hyperparameter tuning
- Cross-validation
- CI/CD pipeline
- Cloud deployment (AWS/GCP)
- Authentication
- Monitoring and logging

---

# Author

**Nader Younes**

Machine Learning Engineer | Data Scientist
