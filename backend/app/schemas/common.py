from pydantic import BaseModel, ConfigDict
from datetime import date
from decimal import Decimal

class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class FruitCreate(BaseModel):
    name: str
    default_spoilage_days: int = 5
    unit: str = "kg"

class FruitOut(ORMModel):
    id: int
    name: str
    default_spoilage_days: int
    unit: str

class VendorFruitUpdate(BaseModel):
    spoilage_days: int | None = None
    safety_stock: Decimal | None = None
    lead_time_days: int | None = None
    target_stock: Decimal | None = None
    is_active: bool | None = None

class PurchaseCreate(BaseModel):
    fruit_id: int
    quantity: Decimal
    unit_cost: Decimal = Decimal("0")
    purchase_date: date
    expiry_date: date | None = None
    supplier: str | None = None

class SaleCreate(BaseModel):
    fruit_id: int
    quantity: Decimal
    unit_price: Decimal = Decimal("0")
    sale_date: date

class SpoilageCreate(BaseModel):
    batch_id: int
    quantity: Decimal
    reason: str
    recorded_date: date
