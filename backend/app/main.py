from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app import models  # noqa: F401
from app.routers import fruits, purchases, inventory, sales, spoilage, analytics

app = FastAPI(title="FruitSense API", version="1.0.0",
    description="Fruit inventory, FEFO sales, spoilage and demand intelligence API")

app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

Base.metadata.create_all(bind=engine)
for router in [fruits.router, purchases.router, inventory.router, sales.router, spoilage.router, analytics.router]:
    app.include_router(router)

@app.get("/")
def root():
    return {"status": "FruitSense API running", "docs": "/docs"}

@app.get("/api/health")
def health():
    return {"ok": True}
