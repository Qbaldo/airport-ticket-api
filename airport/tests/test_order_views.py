from airport.tests.base import BaseViewsTest
from airport.models import Order
from rest_framework import status


class OrderViewTest(BaseViewsTest):
    def test_get_order_list(self):
        response = self.client.get("/api/order/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual([
            order["user"] for order in response.data["results"]],
            [self.user.id, self.user.id])
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 2)

    def test_get_order_detail(self):
        response = self.client.get(f"/api/order/{self.order1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"], self.user.id)

    def test_get_wrong_order_detail(self):
        response = self.client.get("/api/order/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_order(self):
        data = {
            "user": self.user.id
        }
        response = self.client.post("/api/order/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["user"], self.user.id)
        self.assertEqual(Order.objects.count(), 3)

    def test_post_wrong_order(self):
        data = {
            "user": 5544
        }
        response = self.client.post("/api/order/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("user", response.data)
        self.assertEqual(Order.objects.count(), 2)

    def test_put_order(self):
        data = {
            "user": self.user2.id
        }
        response = self.client.put(
            f"/api/order/{self.order1.id}/",
            data, format="json")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Order.objects.count(), 2)

    def test_patch_order(self):
        data = {
            "user": self.user2.id
        }
        response = self.client.patch(
            f"/api/order/{self.order1.id}/",
            data, format="json")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Order.objects.count(), 2)

    def test_delete_order(self):
        response = self.client.delete(f"/api/order/{self.order1.id}/")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Order.objects.count(), 2)
