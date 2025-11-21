from pydantic import BaseModel

class InventoryBase(BaseModel):
    product_id: int
    quantity: int
    warehouse_location: str
    reorder_threshold: int

class InventoryCreate(InventoryBase):
    pass

class InventoryUpdate(BaseModel):
    quantity: int

class Inventory(InventoryBase):
    id: int

    class Config:
        from_attributes = True
