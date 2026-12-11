import unittest

from shop.orders import Line, Order, order_total


class OrderTotalTest(unittest.TestCase):
    def test_adds_lines_and_shipping(self):
        order = Order("A1", [Line("tea", 4.50, 2), Line("cup", 12.00, 1)], shipping=5.00)
        self.assertEqual(order_total(order), 26.00)

    def test_empty_order_costs_only_shipping(self):
        self.assertEqual(order_total(Order("A2", [], shipping=3.00)), 3.00)


if __name__ == "__main__":
    unittest.main()
