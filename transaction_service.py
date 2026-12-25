
from sqlalchemy.orm import Session

from app.database.models import Transaction, FraudAlert


def save_transaction(
    db: Session,
    transaction_data: dict,
    prediction_result: dict,
    actual_label: int | None = None
):
    # Create transaction record
    new_transaction = Transaction(
        transaction_time=transaction_data["Time"],
        amount=transaction_data["Amount"],
        features=transaction_data,
        fraud_score=prediction_result["fraud_score"],
        risk_level=prediction_result["risk_level"],
        recommendation=prediction_result["recommendation"],
        actual_label=actual_label
    )

    db.add(new_transaction)
    db.flush()

    # Generate alert for transactions requiring review
    if prediction_result["risk_level"] in ["REVIEW", "HIGH"]:

        new_alert = FraudAlert(
            transaction_id=new_transaction.id,
            status="PENDING",
            notes="Automated fraud detection alert."
        )

        db.add(new_alert)

    db.commit()
    db.refresh(new_transaction)

    return new_transaction
