from airport.tests.base import BaseViewsTest
from airport.models import AirplaneType
from rest_framework import status


class AirplaneTypeViewsTest(BaseViewsTest):
    def test_get_airplane_type_list(self):
        response = self.client.get("/api/airplane_type/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual([
            airplane_type["model"]
            for airplane_type in response.data["results"]],
            ["737-800", "737-900", "A320"])
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 3)

    def test_get_airplane_type_detail(self):
        response = self.client.get(
            f"/api/airplane_type/{self.airplane_type1.id}/"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.airplane_type1.id)

    def test_get_wrong_airplane_type(self):
        response = self.client.get("/api/airplane_type/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_airplane_type(self):
        data = {
            "manufacturer": "Boeing",
            "model": "737-700",
        }
        response = self.client.post("/api/airplane_type/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["model"], data["model"])
        self.assertEqual(AirplaneType.objects.count(), 4)

    def test_post_wrong_airplane_type(self):
        data = {
            "manufacturer": "Boeing",
            "model": "737-800",
        }
        response = self.client.post("/api/airplane_type/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(AirplaneType.objects.count(), 3)

    def test_put_airplane_type(self):
        data = {
            "manufacturer": "Boeing",
            "model": "737-700",
        }
        response = self.client.put(
            f"/api/airplane_type/{self.airplane_type1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["model"], "737-700")
        airplane_type = AirplaneType.objects.get(id=self.airplane_type1.id)
        self.assertEqual(airplane_type.model, data["model"])

    def test_put_wrong_airplane_type(self):
        data = {
            "manufacturer": "Boeing",
            "model": "737-900",
        }

        response = self.client.put(
            f"/api/airplane_type/{self.airplane_type1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airplane_type = AirplaneType.objects.get(id=self.airplane_type1.id)
        self.assertEqual(airplane_type.manufacturer, "Boeing")
        self.assertEqual(airplane_type.model, "737-800")

    def test_patch_airplane_type(self):
        data = {
            "model": "737-300",
        }
        response = self.client.patch(
            f"/api/airplane_type/{self.airplane_type1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["model"], data["model"])
        airplane_type = AirplaneType.objects.get(id=self.airplane_type1.id)
        self.assertEqual(airplane_type.manufacturer, "Boeing")
        self.assertEqual(airplane_type.model, "737-300")

    def test_patch_wrong_airplane_type(self):
        data = {
            "model": "737-900",
        }
        response = self.client.patch(
            f"/api/airplane_type/{self.airplane_type1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airplane_type = AirplaneType.objects.get(id=self.airplane_type1.id)
        self.assertEqual(airplane_type.model, "737-800")

    def test_delete_airplane_type(self):
        response = self.client.delete(
            f"/api/airplane_type/{self.airplane_type3.id}/"
        )
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            AirplaneType.objects.filter(pk=self.airplane_type3.pk).exists()
        )
        self.assertEqual(AirplaneType.objects.count(), 2)

    def test_delete_wrong_airplane_type(self):
        response = self.client.delete("/api/airplane_type/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(AirplaneType.objects.count(), 3)
