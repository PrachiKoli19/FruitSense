from datetime import date, timedelta
from app.database import Base, engine, SessionLocal
from app.models import Vendor, FruitMaster, VendorFruitSetting, Purchase, InventoryBatch
from app.config import settings

DEFAULT_FRUITS = [
    ("Banana", 4), ("Mango", 5), ("Papaya", 4), ("Grapes", 6),
    ("Apple", 14), ("Orange", 14), ("Watermelon", 7), ("Pineapple", 7),
    ("Guava", 5), ("Pomegranate", 14),
]

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        vendor = db.get(Vendor, settings.DEFAULT_VENDOR_ID)
        if not vendor:
            vendor = Vendor(id=settings.DEFAULT_VENDOR_ID, name="Demo Vendor", shop_name="FruitSense Shop")
            db.add(vendor); db.flush()
        for name, days in DEFAULT_FRUITS:
            fruit = db.query(FruitMaster).filter_by(name=name).first()
            if not fruit:
                fruit = FruitMaster(name=name, default_spoilage_days=days, unit="kg")
                db.add(fruit); db.flush()
            setting = db.query(VendorFruitSetting).filter_by(vendor_id=vendor.id, fruit_id=fruit.id).first()
            if not setting:
                db.add(VendorFruitSetting(vendor_id=vendor.id, fruit_id=fruit.id,
                    spoilage_days=days, safety_stock=3, lead_time_days=1, target_stock=20, is_active=True))
        db.commit()
        if not db.query(Purchase).filter_by(vendor_id=vendor.id).first():
            for fruit_name, qty, cost in [("Banana", 35, 35), ("Apple", 25, 110), ("Mango", 20, 80), ("Orange", 30, 45)]:
                fruit = db.query(FruitMaster).filter_by(name=fruit_name).first()
                expiry = date.today() + timedelta(days=fruit.default_spoilage_days)
                purchase = Purchase(vendor_id=vendor.id, fruit_id=fruit.id, quantity=qty,
                    unit_cost=cost, purchase_date=date.today(), expiry_date=expiry, supplier="Demo Supplier")
                db.add(purchase); db.flush()
                db.add(InventoryBatch(vendor_id=vendor.id, fruit_id=fruit.id, purchase_id=purchase.id,
                    batch_code=f"SEED-{purchase.id}", purchase_date=date.today(), expiry_date=expiry,
                    quantity_received=qty, quantity_remaining=qty, unit_cost=cost))
            db.commit()
        print("FruitSense seed complete.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
