import unittest
from order_model import quote, transition, draft_order

class OrderTests(unittest.TestCase):
    def setUp(self):
        self.catalog={"a":{"approved":True,"inventoryStatus":"in_stock","currency":"USD","priceCents":5500}}
    def test_totals(self):
        q=quote({"a":2},self.catalog,shipping_cents=699,tax_cents=908)
        self.assertEqual(q.total_cents,12607)
        self.assertEqual(q.subtotal_cents,11000)
    def test_quantity(self):
        for qty in (0,-1,100,1.2,True):
            with self.assertRaises(ValueError): quote({"a":qty},self.catalog,shipping_cents=0,tax_cents=0)
    def test_unapproved(self):
        self.catalog["a"]["approved"]=False
        with self.assertRaises(ValueError): quote({"a":1},self.catalog,shipping_cents=0,tax_cents=0)
    def test_unavailable(self):
        self.catalog["a"]["inventoryStatus"]="out_of_stock"
        with self.assertRaises(ValueError): quote({"a":1},self.catalog,shipping_cents=0,tax_cents=0)
    def test_negative_fee(self):
        with self.assertRaises(ValueError): quote({"a":1},self.catalog,shipping_cents=-1,tax_cents=0)
    def test_payment_guard(self):
        with self.assertRaises(ValueError): transition("awaiting_payment","paid")
        self.assertEqual(transition("awaiting_payment","paid",verified_payment_event=True),"paid")
    def test_invalid_transition(self):
        with self.assertRaises(ValueError): transition("draft","shipped")
    def test_checkout_disabled(self):
        q=quote({"a":1},self.catalog,shipping_cents=0,tax_cents=0)
        self.assertFalse(draft_order(q)["checkout_enabled"])
