"""Тести для сервісу замовлення проїзних документів з генерацією JUnit XML-звіту."""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import app as tested_app


class TicketServiceTests(unittest.TestCase):
    def setUp(self):
        tested_app.ORDERS.clear()
        tested_app.NEXT_ORDER_ID = 1
        self.client = tested_app.app.test_client()

    def test_index_endpoint(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "ok")

    def test_create_and_list_order(self):
        payload = {
            "passenger_id": "psg_25",
            "doc_type": "student",
            "months": 1,
            "discount_percent": 10,
        }
        resp = self.client.post("/orders", json=payload)
        self.assertEqual(resp.status_code, 201)
        order = resp.get_json()
        self.assertEqual(order["doc_id"], "TKT-0001")
        self.assertEqual(order["amount"], 292.5)

        list_resp = self.client.get("/orders")
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(len(list_resp.get_json()), 1)

    def test_invalid_payload(self):
        resp = self.client.post("/orders", json={"doc_type": "student"})
        self.assertEqual(resp.status_code, 400)


if __name__ == "__main__":
    os.makedirs("test-reports", exist_ok=True)
    try:
        import xmlrunner
        runner = xmlrunner.XMLTestRunner(output="test-reports")
        unittest.main(testRunner=runner)
    except ImportError:
        unittest.main()
