# FinGuard AI – Intelligent Financial Fraud Detection System

An AI-powered financial fraud detection platform that leverages Machine Learning to identify potentially fraudulent financial transactions, assess transaction risk, and support informed fraud investigation through an interactive analytics dashboard.

Built using **Python, XGBoost, FastAPI, Angular, and PostgreSQL**, FinGuard AI combines predictive analytics, secure authentication, transaction monitoring, and risk visualization into a unified financial intelligence platform.

---

## Project Overview

Financial fraud detection is a challenging machine learning problem, particularly because fraudulent transactions represent only a very small proportion of overall financial activity.

FinGuard AI addresses this challenge by implementing a machine learning-based fraud detection pipeline capable of evaluating transaction patterns and generating fraud risk scores.

The platform provides financial analysts and administrators with an interface to monitor transactions, investigate suspicious activity, and understand the overall fraud landscape.

### Key Objectives

- Detect potentially fraudulent financial transactions using machine learning.
- Generate transaction-level fraud risk scores.
- Categorize transactions into different risk levels.
- Maintain transaction history and fraud investigation records.
- Provide an interactive dashboard for financial risk monitoring.
- Implement secure authentication and role-based access control.

---

## Key Features

### 1. Machine Learning-Based Fraud Detection
- XGBoost-based fraud classification model.
- Comparative evaluation of multiple machine learning algorithms.
- Imbalanced dataset handling and model threshold optimization.
- Transaction-level fraud score generation.

### 2. Intelligent Risk Classification

Transactions are categorized into three risk levels:

| Risk Level | Fraud Score | Interpretation |
|---|---|---|
| LOW | Below 0.13 | Lower predicted fraud risk |
| REVIEW | 0.13 to below 0.98 | Requires further investigation |
| HIGH | 0.98 or above | High predicted fraud risk |

These thresholds are configurable model decision thresholds. Fraud scores should not be interpreted as calibrated probabilities.

### 3. Interactive Analytics Dashboard
- Total transaction monitoring.
- High-risk and suspicious transaction statistics.
- Fraud risk distribution visualization.
- Transaction history overview.
- Fraud alert monitoring.

### 4. Secure Authentication
- JWT-based authentication.
- Argon2 password hashing.
- Role-based access control.
- Administrator and analyst roles.
- Protected API endpoints.

### 5. Transaction Management
- Persistent transaction records.
- Fraud score and risk-level storage.
- Fraud alert tracking.
- Database-backed transaction history.

### 6. Human-in-the-Loop Fraud Investigation

The system supports human review of suspicious transactions rather than automatically blocking financial activity based solely on model predictions.

---

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Angular 20, TypeScript, HTML, CSS |
| Backend | Python, FastAPI |
| Machine Learning | XGBoost, Scikit-learn |
| Data Processing | Pandas, NumPy |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT, Argon2 |
| Data Visualization | Chart.js, ng2-charts |
| API Documentation | Swagger UI |
| Development Environment | VS Code |

---

## Machine Learning Pipeline

The project uses the Credit Card Fraud Detection dataset, containing anonymized transaction features.

### Dataset Information

- Total transactions: 284,807
- Legitimate transactions: 284,315
- Fraudulent transactions: 492
- Input features: 30
- Target variable: Class

The dataset includes:
- Time
- Amount
- Anonymized features V1–V28
- Class (fraud or legitimate)

The dataset is highly imbalanced, making precision, recall, and Precision-Recall AUC particularly important evaluation metrics.

### Data Preprocessing

- Feature and target separation.
- Training and testing split.
- Standardization of Time and Amount features.
- Preservation of anonymized PCA-transformed features.
- Handling of class imbalance during model development.

### Models Evaluated

The following algorithms were explored:

1. Logistic Regression with class weighting
2. Logistic Regression with SMOTE
3. Random Forest
4. XGBoost
5. Isolation Forest

### Model Evaluation

The following results were recorded during model experimentation:

| Model | Precision | Recall | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|
| Weighted Logistic Regression | 0.0610 | 0.9184 | 0.7159 | 0.9722 |
| SMOTE Logistic Regression | 0.0580 | 0.9184 | 0.7249 | 0.9699 |
| Random Forest | 0.8421 | 0.8163 | 0.8452 | 0.9586 |
| XGBoost | 0.5822 | 0.8673 | 0.8531 | 0.9814 |
| Isolation Forest | 0.1972 | 0.2857 | 0.1283 | 0.9531 |

**Selected Model: XGBoost**

XGBoost was selected based on its overall performance across the recorded evaluation metrics, particularly its Precision-Recall AUC and ROC-AUC.

*Note: These are experimental results from the current evaluation workflow, not independently validated production performance. Further validation using an untouched holdout or temporal test set is recommended.*

---

## System Architecture

```text
                 FIN GUARD AI
                       |
          +------------+------------+
          |                         |
     Angular 20                 User Login
     Frontend                  JWT Auth
          |                         |
          +------------+------------+
                       |
                  FastAPI
                   Backend
                       |
          +------------+------------+
          |                         |
    ML Prediction              Authentication
      Service                    Service
          |
      XGBoost Model
          |
     Fraud Score
          |
     Risk Classification
          |
          +------------------------+
          |                        |
     PostgreSQL              Fraud Alerts
          |
    Transaction History
          |
    Analytics Dashboard
```

---

## Project Structure

```text
FinGuard-AI/
│
├── artifacts/
│   └── finguard_xgb.joblib
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── config.py
│   │   └── main.py
│   │
│   ├── create_admin.py
│   └── test_prediction.py
│
├── data/
│   └── raw/
│
├── frontend/
│   ├── src/
│   ├── angular.json
│   └── package.json
│
├── notebooks/
│
├── tests/
│
├── .env.example
├── .gitignore
└── README.md
```

---

## Installation and Setup

### Prerequisites

Ensure the following are installed:

- Python 3.11
- Node.js
- Angular CLI (or use npx)
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Chirag-Rishit/FinGuard-AI.git
cd FinGuard-AI
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the project root using `.env.example` as a reference.

Configure your local PostgreSQL database credentials and JWT secret.

Never commit your actual `.env` file or expose credentials publicly.

### 4. Database Setup

Create a PostgreSQL database named:

```text
finguard_db
```

Initialize the database tables using the project's database initialization module.

### 5. Create an Administrator Account

```bash
python backend/create_admin.py
```

Follow the prompts to create an administrator account.

### 6. Start the Backend

```bash
python -m uvicorn app.main:app --app-dir backend --reload
```

Backend:

`http://127.0.0.1:8000`

Swagger API documentation:

`http://127.0.0.1:8000/docs`

### 7. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Start Angular:

```bash
npx ng serve
```

Frontend:

`http://localhost:4200`

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Backend health check |
| POST | `/api/v1/auth/login` | User authentication |
| POST | `/api/v1/predict` | Predict transaction fraud risk |
| GET | `/api/v1/dashboard/summary` | Retrieve dashboard statistics |
| GET | `/api/v1/transactions` | Retrieve transaction history |
| GET | `/api/v1/alerts` | Retrieve fraud alerts |

Protected endpoints require a valid JWT bearer token.

---

## Security Considerations

- Passwords are hashed using Argon2.
- JWT tokens protect authenticated API requests.
- Role-based authorization restricts access.
- Environment variables are used for sensitive configuration.
- Suspicious transactions are flagged for investigation rather than automatically blocked.

---

## Future Enhancements

- Real-time transaction stream integration.
- Advanced explainable AI using SHAP.
- Fraud pattern and anomaly visualization.
- Analyst-based fraud investigation workflows.
- Email and notification-based fraud alerts.
- Model monitoring and periodic retraining.
- Cloud deployment and scalable infrastructure.
- Improved temporal validation and model calibration.

---

## Disclaimer

FinGuard AI is an academic and portfolio development project intended for educational and research purposes.

It is not a production-certified financial fraud prevention system. Predictions are model-generated risk assessments and should not be treated as definitive evidence of fraud.

---

## Author

**Chirag Rishit**

B.Tech – Computer Science and Engineering (Data Science)

VIT Vellore

- GitHub: [Chirag-Rishit](https://github.com/Chirag-Rishit)
- LinkedIn: [Chirag Rishit](https://www.linkedin.com/in/chirag-rishit-336364380/)

---

*FinGuard AI – Turning Financial Transaction Data into Actionable Risk Intelligence.*
