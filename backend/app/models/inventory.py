from sqlalchemy import Column, Integer, Numeric, Date, DateTime, ForeignKey, String, func
from app.database import Base

class InventoryBatch(Base):
    __tablename__ = "inventory_batches"
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False, index=True)
    fruit_id = Column(Integer, ForeignKey("fruit_master.id"), nullable=False, index=True)
    purchase_id = Column(Integer, ForeignKey("purchases.id"), nullable=True)
    batch_code = Column(String(40), nullable=False, unique=True, index=True)
    purchase_date = Column(Date, nullable=False)
    expiry_date = Column(Date, nullable=False, index=True)
    quantity_received = Column(Numeric(12, 3), nullable=False)
    quantity_remaining = Column(Numeric(12, 3), nullable=False)
    unit_cost = Column(Numeric(12, 2), nullable=False, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
