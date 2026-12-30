
import unittest

from tools import lookup_order_status


class TestOrderLookup(unittest.TestCase):

    def test_existing_order(self):
        result = lookup_order_status("SS101")

        self.assertTrue(result["success"])
        self.assertEqual(result["order_id"], "SS101")
        self.assertEqual(result["status"], "Shipped")

    def test_lowercase_order_id(self):
        result = lookup_order_status("ss101")

        self.assertTrue(result["success"])
        self.assertEqual(result["order_id"], "SS101")

    def test_missing_order(self):
        result = lookup_order_status("SS999")

        self.assertFalse(result["success"])
        self.assertIn("not found", result["message"])


if __name__ == "__main__":
    unittest.main()
