import unittest
from analyse import summarise

class TestRevenue(unittest.TestCase):
    def test_total(self):
        rows=[{"Rank":"1","Industry":"Retail","Revenue (USD millions)":"1,000"},{"Rank":"2","Industry":"Retail","Revenue (USD millions)":"500"}]
        self.assertEqual(summarise(rows),[{"industry":"Retail","revenue_usd_millions":1500}])
    def test_duplicate(self):
        row={"Rank":"1","Industry":"Retail","Revenue (USD millions)":"100"}
        with self.assertRaises(ValueError):
            summarise([row,row])
