from sqlalchemy import Column, Integer, String, Float
from database.db_setup import Base

class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    symbol = Column(String(10), nullable=False, unique=True)
    name = Column(String(50), nullable=False)
    quantity = Column(Integer, nullable=False)
    purchase_price = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Stock(symbol={self.symbol}, name={self.name}, quantity={self.quantity}, price={self.purchase_price})>"
