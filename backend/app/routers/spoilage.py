from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Spoilage, InventoryBatch, FruitMaster
from app.schemas.common import SpoilageCreate
from app.config import settings

router = APIRouter(prefix="/api", tags=["Spoilage"])

@router.get("/spoilage")
def list_spoilage(db: Session = Depends(get_db)):
    rows = db.query(Spoilage, FruitMaster).join(FruitMaster).filter(
        Spoilage.vendor_id == settings.DEFAULT_VENDOR_ID
    ).order_by(Spoilage.recorded_date.desc(), Spoilage.id.desc()).limit(200).all()
    return [{"id": s.id, "fruit_name": f.name, "batch_id": s.batch_id,
        "quantity": float(s.quantity), "reason": s.reason,
        "recorded_date": s.recorded_date.isoformat()} for s, f in rows]

@router.post("/spoilage", status_code=201)
def create_spoilage(payload: SpoilageCreate, db: Session = Depends(get_db)):
    batch = db.get(InventoryBatch, payload.batch_id)
    if not batch or batch.vendor_id != settings.DEFAULT_VENDOR_ID: raise HTTPException(404, "Batch not found")
    if payload.quantity <= 0: raise HTTPException(400, "Quantity must be positive")
    if payload.quantity > batch.quantity_remaining: raise HTTPException(400, "Spoilage quantity exceeds remaining batch stock")
    batch.quantity_remaining -= payload.quantity
    record = Spoilage(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=batch.fruit_id,
        batch_id=batch.id, quantity=payload.quantity, reason=payload.reason,
        recorded_date=payload.recorded_date)
    db.add(record); db.commit(); db.refresh(record)
    return {"message": "Spoilage recorded and stock adjusted", "id": record.id}
