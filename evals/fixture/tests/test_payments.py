import unittest

from shop.payments import GatewayError, charge


class FakeGateway:
    def __init__(self, fail=False):
        self.fail = fail

    def charge(self, card_number, amount):
        if self.fail:
            raise GatewayError("declined")
        return "tx-1"


class ChargeTest(unittest.TestCase):
    def test_returns_transaction_id(self):
        self.assertEqual(charge(FakeGateway(), "4111111111111111", 10.0, "A1"), "tx-1")

    def test_reraises_gateway_errors(self):
        with self.assertRaises(GatewayError):
            charge(FakeGateway(fail=True), "4111111111111111", 10.0, "A1")


if __name__ == "__main__":
    unittest.main()
