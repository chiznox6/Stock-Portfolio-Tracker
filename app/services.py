# app/services.py

from database.db_setup import SessionLocal
from app.models import Stock

# Create a new stock
def add_stock(symbol: str, name: str, quantity: int, purchase_price: float):
    session = SessionLocal()
    try:
        stock = Stock(
            symbol=symbol.upper(),
            name=name,
            quantity=quantity,
            purchase_price=purchase_price
        )
        session.add(stock)
        session.commit()
        session.refresh(stock)
        return stock
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

# Get all stocks
def get_all_stocks():
    session = SessionLocal()
    try:
        stocks = session.query(Stock).all()
        return stocks
    finally:
        session.close()

# Update stock quantity
def update_stock_quantity(symbol: str, quantity: int):
    session = SessionLocal()
    try:
        stock = session.query(Stock).filter(Stock.symbol == symbol.upper()).first()
        if stock:
            stock.quantity = quantity
            session.commit()
            session.refresh(stock)
        return stock
    finally:
        session.close()

# Delete a stock
def delete_stock(symbol: str):
    session = SessionLocal()
    try:
        stock = session.query(Stock).filter(Stock.symbol == symbol.upper()).first()
        if stock:
            session.delete(stock)
            session.commit()
        return stock
    finally:
        session.close()
