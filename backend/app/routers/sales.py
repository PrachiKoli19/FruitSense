from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Sale, FruitMaster
from app.schemas.common import SaleCreate
from app.config import settings
from app.services.fefo_service import allocate_fefo

router = APIRouter(prefix="/api", tags=["Sales"])

@router.get("/sales")
def list_sales(db: Session = Depends(get_db)):
    rows = db.query(Sale, FruitMaster).join(FruitMaster).filter(
        Sale.vendor_id == settings.DEFAULT_VENDOR_ID
    ).order_by(Sale.sale_date.desc(), Sale.id.desc()).limit(300).all()
    return [{"id": s.id, "fruit_id": s.fruit_id, "fruit_name": f.name,
        "quantity": float(s.quantity), "unit_price": float(s.unit_price),
        "total_amount": float(s.total_amount), "sale_date": s.sale_date.isoformat()} for s, f in rows]

@router.post("/sales", status_code=201)
def create_sale(payload: SaleCreate, db: Session = Depends(get_db)):
    if payload.quantity <= 0 or payload.unit_price < 0: raise HTTPException(400, "Quantity must be positive and price cannot be negative")
    if not db.get(FruitMaster, payload.fruit_id): raise HTTPException(404, "Fruit not found")
    sale = Sale(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=payload.fruit_id,
        quantity=payload.quantity, unit_price=payload.unit_price,
        total_amount=payload.quantity * payload.unit_price, sale_date=payload.sale_date)
    try:
        db.add(sale); db.flush()
        allocate_fefo(db, sale, settings.DEFAULT_VENDOR_ID)
        db.commit(); db.refresh(sale)
    except Exception:
        db.rollback()
        raise
    return {"message": "Sale recorded; stock allocated using FEFO", "sale_id": sale.id,
        "total_amount": float(sale.total_amount)}
