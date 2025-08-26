# test_services.py

from app.services import add_stock, get_all_stocks, update_stock_quantity, delete_stock

# 1️⃣ Add a stock
apple = add_stock("AAPL", "Apple Inc.", 10, 150.0)
print(f"Added stock: {apple.symbol}, {apple.name}, Qty: {apple.quantity}, Price: {apple.purchase_price}")

# 2️⃣ Get all stocks
stocks = get_all_stocks()
print("All stocks in portfolio:")
for stock in stocks:
    print(f"{stock.symbol} - {stock.name} - Qty: {stock.quantity} - Price: {stock.purchase_price}")

# 3️⃣ Update stock quantity
updated_stock = update_stock_quantity("AAPL", 20)
print(f"Updated stock: {updated_stock.symbol}, New Qty: {updated_stock.quantity}")

# 4️⃣ Delete a stock
deleted_stock = delete_stock("AAPL")
if deleted_stock:
    print(f"Deleted stock: {deleted_stock.symbol}")
else:
    print("Stock not found for deletion")
