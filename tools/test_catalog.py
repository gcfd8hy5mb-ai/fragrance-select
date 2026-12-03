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
if __name__=="__main__": unittest.main()
