import unittest
from backend.universities import search
class CatalogTest(unittest.TestCase):
    def test_city(self):
        self.assertTrue(all(u["city"]=="Busan" for u in search("Busan")))
    def test_unknown(self):
        self.assertEqual(search("unknown"), [])
    def test_no_fabricated_fees(self):
        self.assertTrue(all(u["tuition"] is None for u in search()))
