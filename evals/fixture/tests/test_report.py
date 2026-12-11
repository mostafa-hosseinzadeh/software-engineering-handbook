import unittest

from shop.orders import Line, Order
from shop.report import summarize


class SummarizeTest(unittest.TestCase):
    def test_summary(self):
        orders = [
            Order("A1", [Line("tea", 4.00, 3)], shipping=2.00),
            Order("A2", [Line("cup", 10.00, 1), Line("tea", 4.00, 1)]),
        ]
        self.assertEqual(summarize(orders), {"count": 2, "revenue": 28.00, "average": 14.00, "top_sku": "tea"})

    def test_no_orders(self):
        self.assertEqual(summarize([]), {"count": 0, "revenue": 0.0, "average": 0.0, "top_sku": None})


if __name__ == "__main__":
    unittest.main()
