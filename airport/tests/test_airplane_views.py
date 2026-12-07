from airport.tests.base import BaseViewsTest
from airport.models import Airplane
from rest_framework import status


class AirplaneViewsTest(BaseViewsTest):

    def test_get_airplane_list(self):
        response = self.client.get("/api/airplane/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [airplane["name"] for airplane in response.data["results"]],
            ["SF-KEJ", "SF-CWT"])
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 2)

    def test_get_airplane_detail(self):
        response = self.client.get(f"/api/airplane/{self.airplane1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.airplane1.id)

    def test_get_airplane_list_by_type(self):
        response = self.client.get("/api/airplane/?airplane_type=1")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        airplane_names = [data["name"] for data in response.data["results"]]
        self.assertEqual(airplane_names, ["SF-KEJ"])
        self.assertEqual(len(airplane_names), 1)
        self.assertEqual(response.data["count"], 1)

    def test_get_wrong_airplane_detail(self):
        response = self.client.get("/api/airplane/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_airplane(self):
        data = {
            "name": "AS-KEJ",
            "rows": 20,
            "seats_in_row": 2,
            "airplane_type": self.airplane_type2.id,
        }
        response = self.client.post("/api/airplane/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], data["name"])
        self.assertEqual(response.data["rows"], data["rows"])
        self.assertEqual(response.data["seats_in_row"], data["seats_in_row"])
        self.assertEqual(response.data["airplane_type"], data["airplane_type"])

    def test_post_wrong_airplane(self):
        data = {
            "name": "AS-KEJ",
            "rows": 20,
            "seats_in_row": 2,
            "airplane_type": 9,
        }
        response = self.client.post("/api/airplane/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Airplane.objects.count(), 2)

    def test_put_airplane(self):
        data = {
            "name": "AS-KEJ",
            "rows": 20,
            "seats_in_row": 2,
            "airplane_type": self.airplane_type1.id,
        }
        response = self.client.put(
            f"/api/airplane/{self.airplane1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], data["name"])
        airplane = Airplane.objects.get(id=self.airplane1.id)
        self.assertEqual(airplane.name, data["name"])
        self.assertEqual(airplane.rows, data["rows"])
        self.assertEqual(airplane.seats_in_row, data["seats_in_row"])
        self.assertEqual(airplane.airplane_type.id, self.airplane_type1.id)

    def test_put_wrong_airplane(self):
        data = {
            "name": "AS-KEJ",
            "rows": 20,
            "seats_in_row": 2,
            "airplane_type": 9,
        }
        response = self.client.put(
            f"/api/airplane/{self.airplane1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airplane = Airplane.objects.get(id=self.airplane1.id)
        self.assertEqual(airplane.name, "SF-KEJ")
        self.assertEqual(airplane.rows, 30)
        self.assertEqual(airplane.seats_in_row, 4)
        self.assertEqual(airplane.airplane_type.id, 1)

    def test_patch_airplane(self):
        data = {
            "name": "AS-KEJ",
        }
        response = self.client.patch(
            f"/api/airplane/{self.airplane1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], data["name"])
        airplane = Airplane.objects.get(id=self.airplane1.id)
        self.assertEqual(airplane.name, "AS-KEJ")
        self.assertEqual(airplane.rows, 30)
        self.assertEqual(airplane.seats_in_row, 4)
        self.assertEqual(airplane.airplane_type.id, 1)

    def test_patch_wrong_airplane(self):
        data = {
            "name": "SB-KBJ",
            "airplane_type": 9,
        }
        response = self.client.patch(
            f"/api/airplane/{self.airplane1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airplane = Airplane.objects.get(id=self.airplane1.id)
        self.assertEqual(airplane.name, "SF-KEJ")
        self.assertEqual(airplane.airplane_type.id, 1)

    def test_delete_airplane(self):
        self.airplane3 = Airplane.objects.create(
            name="AB-HGW",
            rows=20,
            seats_in_row=2,
            airplane_type=self.airplane_type1
        )
        response = self.client.delete(f"/api/airplane/{self.airplane3.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Airplane.objects.filter(pk=self.airplane3.pk).exists())
        self.assertEqual(Airplane.objects.count(), 2)

    def test_delete_wrong_airplane(self):
        response = self.client.delete("/api/airplane/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Airplane.objects.count(), 2)
