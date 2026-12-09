"""Prelaunch order domain model. No payment, network, or customer-data persistence."""
from dataclasses import dataclass
from typing import Mapping
from uuid import uuid4

@dataclass(frozen=True)
class OrderLine:
    product_id: str
    quantity: int
    unit_cents: int

@dataclass(frozen=True)
class Quote:
    lines: tuple
    subtotal_cents: int
    shipping_cents: int
    tax_cents: int
    total_cents: int
    currency: str = "USD"

def quote(cart: Mapping, catalog: Mapping, *, shipping_cents: int, tax_cents: int):
    """Server-side design: shipping/tax must originate from trusted services, never client input."""
    if not cart or len(cart)>100: raise ValueError("Invalid cart")
    if any(type(x) is not int or x<0 for x in (shipping_cents,tax_cents)):
        raise ValueError("Invalid shipping or tax quote")
    lines=[]
    for product_id,qty in cart.items():
        if type(qty) is not int or not 1<=qty<=99: raise ValueError("Invalid quantity")
        p=catalog.get(product_id)
        if not p or p.get("approved") is not True or p.get("inventoryStatus")!="in_stock":
            raise ValueError("Product unavailable")
        if p.get("currency")!="USD" or type(p.get("priceCents")) is not int or p["priceCents"]<=0:
            raise ValueError("Invalid catalog price")
        lines.append(OrderLine(product_id,qty,p["priceCents"]))
    subtotal=sum(x.quantity*x.unit_cents for x in lines)
    return Quote(tuple(lines),subtotal,shipping_cents,tax_cents,subtotal+shipping_cents+tax_cents)

TRANSITIONS={
    "draft":{"awaiting_payment","cancelled"},
    "awaiting_payment":{"paid","cancelled","payment_failed"},
    "payment_failed":{"awaiting_payment","cancelled"},
    "paid":{"fulfillment_pending","refund_pending"},
    "fulfillment_pending":{"shipped","refund_pending"},
    "shipped":{"delivered","refund_pending"},
    "delivered":{"refund_pending"},
    "refund_pending":{"refunded"},
    "refunded":set(),"cancelled":set()
}
PAYMENT_EVENTS={"paid","payment_failed","refunded"}

def transition(current,target,*,verified_payment_event=False):
    if target not in TRANSITIONS.get(current,set()): raise ValueError("Invalid order transition")
    if target in PAYMENT_EVENTS and verified_payment_event is not True:
        raise ValueError("Verified processor event required")
    return target

def draft_order(quote_snapshot):
    if not isinstance(quote_snapshot,Quote): raise ValueError("Validated quote required")
    return {"id":str(uuid4()),"status":"draft","quote":quote_snapshot,"checkout_enabled":False}
