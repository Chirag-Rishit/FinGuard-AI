
import sys
from pathlib import Path
from getpass import getpass

# Add backend directory to Python path
BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR))

from sqlalchemy.exc import IntegrityError

from app.database.connection import SessionLocal
from app.database.models import User
from app.core.security import hash_password


def create_admin():

    print("\n========== FinGuard AI Admin Setup ==========\n")

    email = input("Admin email: ").strip().lower()
    full_name = input("Admin full name: ").strip()

    if not email or "@" not in email:
        print("Invalid email address.")
        return

    if not full_name:
        print("Full name cannot be empty.")
        return

    password = getpass("Create admin password: ")
    confirm_password = getpass("Confirm admin password: ")

    if len(password) < 12:
        print("Password must contain at least 12 characters.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    db = SessionLocal()

    try:

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("An account with this email already exists.")
            return

        admin = User(
            email=email,
            full_name=full_name,
            hashed_password=hash_password(password),
            role="ADMIN",
            is_active=True
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("\nAdmin account created successfully!")
        print("User ID:", admin.id)
        print("Email:", admin.email)
        print("Role:", admin.role)

    except IntegrityError:
        db.rollback()
        print("Account creation failed: email already exists.")

    except Exception as error:
        db.rollback()
        print("Admin creation failed:", str(error))

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
