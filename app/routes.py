# app/routes.py

from fastapi import APIRouter, HTTPException
from typing import List
from app.services import add_stock, get_all_stocks, update_stock_quantity, delete_stock
from pydantic import BaseModel

# 1️⃣ Define Pydantic models for request/response validation
class StockCreate(BaseModel):
    symbol: str
    name: str
    quantity: int
    purchase_price: float

class StockResponse(BaseModel):
    symbol: str
    name: str
    quantity: int
    purchase_price: float

# 2️⃣ Initialize API router
router = APIRouter()

# 3️⃣ Create stock endpoint
@router.post("/stocks/", response_model=StockResponse)
def create_stock(stock: StockCreate):
    added_stock = add_stock(stock.symbol, stock.name, stock.quantity, stock.purchase_price)
    return added_stock

# 4️⃣ Get all stocks endpoint
@router.get("/stocks/", response_model=List[StockResponse])
def read_stocks():
    return get_all_stocks()

# 5️⃣ Update stock quantity endpoint
@router.put("/stocks/{symbol}", response_model=StockResponse)
def update_stock(symbol: str, quantity: int):
    updated = update_stock_quantity(symbol, quantity)
    if not updated:
        raise HTTPException(status_code=404, detail="Stock not found")
    return updated

# 6️⃣ Delete a stock endpoint
@router.delete("/stocks/{symbol}", response_model=StockResponse)
def remove_stock(symbol: str):
    deleted = delete_stock(symbol)
    if not deleted:
        raise HTTPException(status_code=404, detail="Stock not found")
    return deleted
