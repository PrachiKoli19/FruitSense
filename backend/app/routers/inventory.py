from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.config import settings
from app.services.inventory_service import inventory_rows

router = APIRouter(prefix="/api", tags=["Inventory"])

@router.get("/inventory")
def get_inventory(db: Session = Depends(get_db)):
    return inventory_rows(db, settings.DEFAULT_VENDOR_ID)
