from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date, timedelta
from app.database import get_db
from app.models import Sale, FruitMaster
from app.config import settings
from app.services.prediction_service import build_predictions
from app.services.restocking_service import restocking_suggestions

router = APIRouter(prefix="/api", tags=["Analytics"])

@router.get("/analytics/weekly")
def weekly_analytics(db: Session = Depends(get_db)):
    today = date.today()
    start = today - timedelta(days=6)
    rows = db.query(Sale.sale_date, func.sum(Sale.quantity), func.sum(Sale.total_amount)).filter(
        Sale.vendor_id == settings.DEFAULT_VENDOR_ID, Sale.sale_date >= start, Sale.sale_date <= today
    ).group_by(Sale.sale_date).all()
    grouped = {d: (float(q or 0), float(a or 0)) for d, q, a in rows}
    daily = []
    for i in range(7):
        d = start + timedelta(days=i)
        q, amount = grouped.get(d, (0, 0))
        daily.append({"date": d.isoformat(), "quantity": q, "revenue": amount})
    fruit_rows = db.query(FruitMaster.name, func.sum(Sale.quantity)).join(
        Sale, Sale.fruit_id == FruitMaster.id
    ).filter(Sale.vendor_id == settings.DEFAULT_VENDOR_ID,
        Sale.sale_date >= start, Sale.sale_date <= today).group_by(FruitMaster.name).all()
    return {"daily": daily, "top_fruits": [{"fruit": n, "quantity": float(q)} for n, q in fruit_rows]}

@router.get("/predictions")
def predictions(days: int = 7, db: Session = Depends(get_db)):
    return build_predictions(db, settings.DEFAULT_VENDOR_ID, max(1, min(days, 30)))

@router.get("/restocking")
def restocking(db: Session = Depends(get_db)):
    return restocking_suggestions(db, settings.DEFAULT_VENDOR_ID)

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    from app.models import InventoryBatch, Spoilage
    today = date.today()
    stock_rows = db.query(func.sum(InventoryBatch.quantity_remaining)).filter(
        InventoryBatch.vendor_id == settings.DEFAULT_VENDOR_ID,
        InventoryBatch.quantity_remaining > 0
    ).scalar()
    revenue = db.query(func.sum(Sale.total_amount)).filter(
        Sale.vendor_id == settings.DEFAULT_VENDOR_ID, Sale.sale_date == today
    ).scalar()
    sold = db.query(func.sum(Sale.quantity)).filter(
        Sale.vendor_id == settings.DEFAULT_VENDOR_ID, Sale.sale_date == today
    ).scalar()
    fruit_count = db.query(FruitMaster).count()
    expiring = db.query(InventoryBatch).filter(
        InventoryBatch.vendor_id == settings.DEFAULT_VENDOR_ID,
        InventoryBatch.quantity_remaining > 0,
        InventoryBatch.expiry_date <= today + timedelta(days=2)
    ).count()
    return {"total_stock": float(stock_rows or 0), "today_revenue": float(revenue or 0),
        "today_quantity_sold": float(sold or 0), "fruit_types": fruit_count,
        "batches_expiring_soon": expiring}
