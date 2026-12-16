from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import timedelta
from uuid import uuid4
from app.database import get_db
from app.models import Purchase, InventoryBatch, FruitMaster, VendorFruitSetting
from app.schemas.common import PurchaseCreate
from app.config import settings

router = APIRouter(prefix="/api", tags=["Purchases"])

@router.get("/purchases")
def list_purchases(db: Session = Depends(get_db)):
    rows = db.query(Purchase, FruitMaster).join(FruitMaster).filter(
        Purchase.vendor_id == settings.DEFAULT_VENDOR_ID
    ).order_by(Purchase.purchase_date.desc(), Purchase.id.desc()).limit(200).all()
    return [{"id": p.id, "fruit_id": p.fruit_id, "fruit_name": f.name,
        "quantity": float(p.quantity), "unit_cost": float(p.unit_cost),
        "purchase_date": p.purchase_date.isoformat(), "expiry_date": p.expiry_date.isoformat(),
        "supplier": p.supplier} for p, f in rows]

@router.post("/purchases", status_code=201)
def create_purchase(payload: PurchaseCreate, db: Session = Depends(get_db)):
    fruit = db.get(FruitMaster, payload.fruit_id)
    if not fruit: raise HTTPException(404, "Fruit not found")
    if payload.quantity <= 0 or payload.unit_cost < 0: raise HTTPException(400, "Quantity must be positive and cost cannot be negative")
    setting = db.query(VendorFruitSetting).filter_by(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=fruit.id).first()
    expiry = payload.expiry_date or (payload.purchase_date + timedelta(days=setting.spoilage_days if setting else fruit.default_spoilage_days))
    if expiry < payload.purchase_date: raise HTTPException(400, "Expiry date cannot be before purchase date")
    purchase = Purchase(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=fruit.id,
        quantity=payload.quantity, unit_cost=payload.unit_cost, purchase_date=payload.purchase_date,
        expiry_date=expiry, supplier=payload.supplier)
    db.add(purchase); db.flush()
    batch = InventoryBatch(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=fruit.id, purchase_id=purchase.id,
        batch_code=f"FS-{purchase.id}-{uuid4().hex[:6].upper()}", purchase_date=payload.purchase_date,
        expiry_date=expiry, quantity_received=payload.quantity, quantity_remaining=payload.quantity,
        unit_cost=payload.unit_cost)
    db.add(batch); db.commit(); db.refresh(purchase)
    return {"message": "Purchase recorded and inventory batch created", "purchase_id": purchase.id,
        "batch_code": batch.batch_code, "expiry_date": expiry.isoformat()}
