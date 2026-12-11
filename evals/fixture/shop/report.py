"""Daily sales summary."""
from shop.orders import order_total


def summarize(orders):
    """Return a dict with order count, revenue, average order value and the top SKU by quantity."""
    count = 0
    revenue = 0.0
    quantities = {}
    for order in orders:
        count += 1
        revenue += order_total(order)
        for line in order.lines:
            if line.sku in quantities:
                quantities[line.sku] = quantities[line.sku] + line.quantity
            else:
                quantities[line.sku] = line.quantity
    if count > 0:
        average = round(revenue / count, 2)
    else:
        average = 0.0
    top_sku = None
    top_quantity = 0
    for sku in quantities:
        if quantities[sku] > top_quantity:
            top_quantity = quantities[sku]
            top_sku = sku
    return {"count": count, "revenue": round(revenue, 2), "average": average, "top_sku": top_sku}
