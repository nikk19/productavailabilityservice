from ..models.general_vendor import GeneralVendor


def normalize_vendor(vendor_name: str, data: dict):

    stock = 0
    price = None

    # vendor1 style
    if "inventory" in data and "status" in data and "cost" in data:
        try:
            price = float(data["cost"])
        except:
            return None

        inv = data.get("inventory")
        status = str(data.get("status", "")).upper()

        if inv is None and status == "IN_STOCK":
            stock = 5
        elif isinstance(inv, int) and inv > 0:
            stock = inv
        else:
            stock = 0

    # vendor2 style
    elif "inventory_count" in data or "available" in data:
        try:
            price = float(data.get("price_value"))
        except:
            return None

        cnt = data.get("inventory_count")

        if isinstance(cnt, int) and cnt > 0:
            stock = cnt
        elif data.get("available") is True:
            stock = 5
        else:
            stock = 0

    else:
        return None

    return NormalizedVendor(vendor=vendor_name, stock=stock, price=price)
