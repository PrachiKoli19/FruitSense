from decimal import Decimal
from fastapi import HTTPException
from app.models import InventoryBatch, SaleAllocation

def allocate_fefo(db, sale, vendor_id):
    remaining = Decimal(str(sale.quantity))
    batches = db.query(InventoryBatch).filter(
        InventoryBatch.vendor_id == vendor_id,
        InventoryBatch.fruit_id == sale.fruit_id,
        InventoryBatch.quantity_remaining > 0,
        InventoryBatch.expiry_date >= sale.sale_date
    ).order_by(InventoryBatch.expiry_date.asc(), InventoryBatch.purchase_date.asc(), InventoryBatch.id.asc()).with_for_update().all()
    available = sum((Decimal(str(b.quantity_remaining)) for b in batches), Decimal("0"))
    if available < remaining:
        raise HTTPException(status_code=400, detail=f"Insufficient usable stock. Available: {available}")
    for batch in batches:
        if remaining <= 0:
            break
        take = min(Decimal(str(batch.quantity_remaining)), remaining)
        batch.quantity_remaining = Decimal(str(batch.quantity_remaining)) - take
        db.add(SaleAllocation(sale_id=sale.id, batch_id=batch.id, quantity=take))
        remaining -= take
