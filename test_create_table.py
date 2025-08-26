from database.db_setup import engine, Base
from app.models import Stock

print("🔹 Creating tables in the database...")
Base.metadata.create_all(engine)
print("Tables created successfully.")
