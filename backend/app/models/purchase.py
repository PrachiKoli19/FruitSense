from sqlalchemy import Column, Integer, Numeric, Date, DateTime, ForeignKey, String, func
from app.database import Base

class Purchase(Base):
    __tablename__ = "purchases"
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False, index=True)
    fruit_id = Column(Integer, ForeignKey("fruit_master.id"), nullable=False, index=True)
    quantity = Column(Numeric(12, 3), nullable=False)
    unit_cost = Column(Numeric(12, 2), nullable=False, default=0)
    purchase_date = Column(Date, nullable=False)
    expiry_date = Column(Date, nullable=False)
    supplier = Column(String(120), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
