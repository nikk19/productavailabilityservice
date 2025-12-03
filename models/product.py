from pydantic import BaseModel
from typing import List, Optional
from .general_vendor import GeneralVendor
 


class ProductResponse(BaseModel):
    sku: str
    best_vendor: Optional[GeneralVendor]
    status: str
