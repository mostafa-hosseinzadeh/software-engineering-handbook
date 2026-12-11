"""Order totals."""
from dataclasses import dataclass, field


@dataclass
class Line:
    sku: str
    unit_price: float
    quantity: int
    refunded: bool = False


@dataclass
class Order:
    order_id: str
    lines: list = field(default_factory=list)
    shipping: float = 0.0


def line_total(line):
    return line.unit_price * line.quantity


def order_total(order):
    """Total to charge: every line plus shipping, rounded to cents."""
    subtotal = 0.0
    for line in order.lines:
        subtotal += line_total(line)
    total = subtotal + order.shipping
    return round(total, 2)
