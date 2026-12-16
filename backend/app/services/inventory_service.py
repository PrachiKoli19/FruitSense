from decimal import Decimal
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import InventoryBatch, FruitMaster

def stock_by_fruit(db: Session, vendor_id: int):
    rows = db.query(
        InventoryBatch.fruit_id,
        func.coalesce(func.sum(InventoryBatch.quantity_remaining), 0)
    ).filter(
        InventoryBatch.vendor_id == vendor_id,
        InventoryBatch.quantity_remaining > 0
    ).group_by(InventoryBatch.fruit_id).all()
    return {fruit_id: Decimal(str(qty or 0)) for fruit_id, qty in rows}

def inventory_rows(db: Session, vendor_id: int):
    fruits = db.query(FruitMaster).order_by(FruitMaster.name).all()
    stock = stock_by_fruit(db, vendor_id)
    result = []
    for fruit in fruits:
        batches = db.query(InventoryBatch).filter(
            InventoryBatch.vendor_id == vendor_id,
            InventoryBatch.fruit_id == fruit.id,
            InventoryBatch.quantity_remaining > 0
        ).order_by(InventoryBatch.expiry_date).all()
        result.append({
            "fruit_id": fruit.id, "fruit_name": fruit.name, "unit": fruit.unit,
            "stock": float(stock.get(fruit.id, 0)),
            "batches": [{
                "id": b.id, "batch_code": b.batch_code,
                "expiry_date": b.expiry_date.isoformat(),
                "quantity_remaining": float(b.quantity_remaining),
                "unit_cost": float(b.unit_cost)
            } for b in batches]
        })
    return result
