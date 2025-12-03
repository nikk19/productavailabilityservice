
from typing import Dict,Any,Optional
from ..models.general_vendor import GeneralVendor
vendors = {
    "vendor1": {
        "SKU113": {
            "inventory": None,
            "status": "IN_STOCK",
            "cost": "50.00"
        },
        "SKU555": {
            "inventory": 0,
            "status": "OUT_OF_STOCK",
            "cost": "80.00"
        }
    },
    "vendor2": {
        "SKU113": {
            "inventory_count": 2,
            "available": True,
            "price_value": 52.90
        },
        "SKU555": {
            "inventory_count": 0,
            "available": False,
            "price_value": 40.00
        }
    }
}
