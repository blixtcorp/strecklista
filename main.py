from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles # Import this
from database import create_db_and_tables
from routers import users, items, purchase
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Office Snack Vending Machine")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(users.router)
app.include_router(items.router)
app.include_router(purchase.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, change this to your specific domain
    allow_methods=["*"],
    allow_headers=["*"],)

# --- Mount the Static Files ---
# This allows you to access index.html at http://127.0.0.1:8000/static/index.html
app.mount("/", StaticFiles(directory="static", html=True), name="static")