# run.py

from fastapi import FastAPI
from app.routes import router  # import the router from your routes.py

app = FastAPI(title="Stock Portfolio Tracker")

# Include all routes from app/routes.py
app.include_router(router)

# Optional root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Stock Portfolio Tracker API"}
