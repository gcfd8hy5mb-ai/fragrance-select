import unittest
from manage_catalog import review, export_approved
from validate_catalog import validate

def product(**changes):
    row=dict(id="test-1",sku="TEST-1",brand="Example",name="Example fragrance",type="Eau de Parfum",category="unisex",priceCents=10000,currency="USD",sizeMl=50,scentFamily=None,inventoryStatus="in_stock",verifiedAt="2025-01-01",featured=False,approved=True,wholesaleCostCents=6000,supplierProductId="private-reference",supplierSecret="private-test")
    row.update(changes)
    return row

class CatalogTests(unittest.TestCase):
    def test_margin(self):
        self.assertEqual(review([product()])[0]["grossMarginPercent"],"40.00")
    def test_private_fields_removed(self):
        row=export_approved([product()])[0]
        for key in ("wholesaleCostCents","supplierProductId","supplierSecret"):
            self.assertNotIn(key,row)
    def test_approval(self):
        self.assertEqual(export_approved([product(approved=False)]),[])
    def test_stock(self):
        self.assertEqual(export_approved([product(inventoryStatus="out_of_stock")]),[])
    def test_duplicate(self):
        with self.assertRaises(ValueError): export_approved([product(),product()])
    def test_price(self):
        with self.assertRaises(ValueError): export_approved([product(priceCents=-1)])
    def test_public_rejects_private(self):
        with self.assertRaises(ValueError): validate([product()])
    def test_direct_public_stock_gate(self):
        row=export_approved([product()])[0]
        for status in ("out_of_stock","unverified"):
            with self.assertRaises(ValueError): validate([{**row,"inventoryStatus":status}])
    def test_casefold_sku(self):
        with self.assertRaises(ValueError): export_approved([product(),product(id="test-2",sku="test-1")])
    def test_unsafe_id(self):
        with self.assertRaises(ValueError): export_approved([product(id="constructor")])
    def test_public_approval_gate(self):
        row=export_approved([product()])[0]
        with self.assertRaises(ValueError): validate([{**row,"approved":False}])
if __name__=="__main__": unittest.main()
