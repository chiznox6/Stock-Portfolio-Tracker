# test_db.py
from database.db_setup import engine, Base

# Import all models here once they exist
# from app import models

print("🔹 Creating database...")

# Create all tables defined in models (currently none)
Base.metadata.create_all(bind=engine)

print(" Database setup complete.")
