from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import FruitMaster, VendorFruitSetting
from app.schemas.common import FruitCreate, FruitOut, VendorFruitUpdate
from app.config import settings

router = APIRouter(prefix="/api", tags=["Fruits"])

@router.get("/fruits", response_model=list[FruitOut])
def list_fruits(db: Session = Depends(get_db)):
    return db.query(FruitMaster).order_by(FruitMaster.name).all()

@router.post("/fruits", response_model=FruitOut, status_code=201)
def create_fruit(payload: FruitCreate, db: Session = Depends(get_db)):
    if payload.default_spoilage_days < 1:
        raise HTTPException(400, "Spoilage days must be at least 1")
    if db.query(FruitMaster).filter(FruitMaster.name.ilike(payload.name.strip())).first():
        raise HTTPException(400, "Fruit already exists")
    fruit = FruitMaster(name=payload.name.strip(), default_spoilage_days=payload.default_spoilage_days, unit=payload.unit)
    db.add(fruit); db.flush()
    db.add(VendorFruitSetting(vendor_id=settings.DEFAULT_VENDOR_ID, fruit_id=fruit.id,
        spoilage_days=payload.default_spoilage_days, safety_stock=3, lead_time_days=1, target_stock=20, is_active=True))
    db.commit(); db.refresh(fruit)
    return fruit

@router.put("/fruits/{fruit_id}", response_model=FruitOut)
def update_fruit(fruit_id: int, payload: FruitCreate, db: Session = Depends(get_db)):
    fruit = db.get(FruitMaster, fruit_id)
    if not fruit: raise HTTPException(404, "Fruit not found")
    fruit.name = payload.name.strip()
    fruit.default_spoilage_days = payload.default_spoilage_days
    fruit.unit = payload.unit
    db.commit(); db.refresh(fruit)
    return fruit

@router.get("/vendor-fruits")
def list_vendor_fruits(db: Session = Depends(get_db)):
    rows = db.query(VendorFruitSetting, FruitMaster).join(FruitMaster).filter(
        VendorFruitSetting.vendor_id == settings.DEFAULT_VENDOR_ID
    ).order_by(FruitMaster.name).all()
    return [{
        "id": s.id, "fruit_id": s.fruit_id, "fruit_name": f.name, "unit": f.unit,
        "default_spoilage_days": f.default_spoilage_days, "spoilage_days": s.spoilage_days,
        "safety_stock": float(s.safety_stock), "lead_time_days": s.lead_time_days,
        "target_stock": float(s.target_stock), "is_active": s.is_active
    } for s, f in rows]

@router.put("/vendor-fruits/{setting_id}")
def update_vendor_fruit(setting_id: int, payload: VendorFruitUpdate, db: Session = Depends(get_db)):
    setting = db.get(VendorFruitSetting, setting_id)
    if not setting: raise HTTPException(404, "Vendor fruit setting not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        if value is not None: setattr(setting, key, value)
    db.commit(); db.refresh(setting)
    fruit = db.get(FruitMaster, setting.fruit_id)
    return {"id": setting.id, "fruit_id": fruit.id, "fruit_name": fruit.name,
        "spoilage_days": setting.spoilage_days, "safety_stock": float(setting.safety_stock),
        "lead_time_days": setting.lead_time_days, "target_stock": float(setting.target_stock),
        "is_active": setting.is_active}
