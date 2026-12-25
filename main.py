
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
import traceback

from app.api.auth import router as auth_router
from app.core.dependencies import require_role

from app.schemas.transaction import TransactionInput
from app.services.prediction_service import predict_transaction
from app.services.transaction_service import save_transaction

from app.database.connection import get_db
from app.database.models import Transaction, FraudAlert


# --------------------------------------------------
# APPLICATION INITIALIZATION
# --------------------------------------------------

app = FastAPI(
    title="FinGuard AI",
    description="Intelligent Financial Fraud Detection System",
    version="1.0.0"
)

app.include_router(auth_router)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# HOME AND HEALTH CHECK
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to FinGuard AI API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": True
    }


# --------------------------------------------------
# FRAUD PREDICTION API
# ADMIN + ANALYST
# --------------------------------------------------

@app.post("/api/v1/predict")
def predict(
    transaction: TransactionInput,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("ADMIN", "ANALYST"))
):
    try:
        transaction_data = transaction.model_dump()

        result = predict_transaction(transaction_data)

        saved_transaction = save_transaction(
            db=db,
            transaction_data=transaction_data,
            prediction_result=result
        )

        return {
            "transaction_id": saved_transaction.id,
            **result,
            "database_status": "saved"
        }

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        db.rollback()
        print("PREDICTION DATABASE ERROR:", repr(error))
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail="Prediction or database operation failed."
        )


# --------------------------------------------------
# DASHBOARD SUMMARY API
# ADMIN + ANALYST
# --------------------------------------------------

@app.get("/api/v1/dashboard/summary")
def dashboard_summary(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("ADMIN", "ANALYST"))
):
    try:
        total_transactions = (
            db.query(func.count(Transaction.id)).scalar() or 0
        )

        high_risk = (
            db.query(func.count(Transaction.id))
            .filter(Transaction.risk_level == "HIGH")
            .scalar() or 0
        )

        review_transactions = (
            db.query(func.count(Transaction.id))
            .filter(Transaction.risk_level == "REVIEW")
            .scalar() or 0
        )

        low_risk = (
            db.query(func.count(Transaction.id))
            .filter(Transaction.risk_level == "LOW")
            .scalar() or 0
        )

        pending_alerts = (
            db.query(func.count(FraudAlert.id))
            .filter(FraudAlert.status == "PENDING")
            .scalar() or 0
        )

        return {
            "total_transactions": total_transactions,
            "high_risk_transactions": high_risk,
            "review_transactions": review_transactions,
            "low_risk_transactions": low_risk,
            "pending_alerts": pending_alerts
        }

    except Exception as error:
        print("DASHBOARD SUMMARY ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve dashboard summary."
        )


# --------------------------------------------------
# TRANSACTION HISTORY API
# ADMIN + ANALYST
# --------------------------------------------------

@app.get("/api/v1/transactions")
def get_transactions(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("ADMIN", "ANALYST"))
):
    try:
        transactions = (
            db.query(Transaction)
            .order_by(desc(Transaction.created_at))
            .limit(100)
            .all()
        )

        return [
            {
                "transaction_id": transaction.id,
                "transaction_time": transaction.transaction_time,
                "amount": transaction.amount,
                "fraud_score": transaction.fraud_score,
                "risk_level": transaction.risk_level,
                "recommendation": transaction.recommendation,
                "created_at": transaction.created_at
            }
            for transaction in transactions
        ]

    except Exception as error:
        print("TRANSACTION HISTORY ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve transaction history."
        )


# --------------------------------------------------
# FRAUD ALERTS API
# ADMIN + ANALYST
# --------------------------------------------------

@app.get("/api/v1/alerts")
def get_alerts(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("ADMIN", "ANALYST"))
):
    try:
        alerts = (
            db.query(FraudAlert)
            .order_by(desc(FraudAlert.created_at))
            .limit(100)
            .all()
        )

        return [
            {
                "alert_id": alert.id,
                "transaction_id": alert.transaction_id,
                "status": alert.status,
                "notes": alert.notes,
                "reviewed_by": alert.reviewed_by,
                "created_at": alert.created_at
            }
            for alert in alerts
        ]

    except Exception as error:
        print("FRAUD ALERTS ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve fraud alerts."
        )
