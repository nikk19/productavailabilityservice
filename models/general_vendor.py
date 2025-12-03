from pydantic import BaseModel

class GeneralVendor(BaseModel):
    vendor: str
    stock: int
    price: float