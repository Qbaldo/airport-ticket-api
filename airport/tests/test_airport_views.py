from airport.tests.base import BaseViewsTest
from airport.models import Airport
from rest_framework import status


class AirportViewsTest(BaseViewsTest):
    def test_get_airport_list(self):
        response = self.client.get("/api/airport/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([
            airport["iata_code"] for airport in response.data["results"]],
            ["WAW", "BER"])
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 2)

    def test_get_airport_detail(self):
        response = self.client.get(f"/api/airport/{self.airport1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.airport1.id)

    def test_get_wrong_airport(self):
        response = self.client.get("/api/airport/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_filter_airports(self):
        response = self.client.get("/api/airport/?country=Germany")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [airport["iata_code"] for airport in response.data["results"]],
            ["BER"])
        self.assertEqual(response.data["count"], 1)

    def test_post_airport(self):
        data = {
            "name": "Václav Havel Airport Prague",
            "closest_big_city": "Prague",
            "iata_code": "PRG",
            "country": "Czechia",
        }
        response = self.client.post("/api/airport/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["iata_code"], data["iata_code"])
        self.assertEqual(Airport.objects.count(), 3)

    def test_post_wrong_airport(self):
        data = {
            "name": "Berlin Brandenburg",
            "closest_big_city": "Berlin",
            "iata_code": "BER",
            "country": "Germany",
        }
        response = self.client.post("/api/airport/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Airport.objects.count(), 2)

    def test_put_airport(self):
        data = {
            "name": "Port Lotniczy Warszawa-Modlin",
            "closest_big_city": "Warszawa",
            "iata_code": "WMI",
            "country": "Polska",
        }
        response = self.client.put(
            f"/api/airport/{self.airport1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["iata_code"], "WMI")
        airport = Airport.objects.get(id=self.airport1.id)
        self.assertEqual(airport.iata_code, data["iata_code"])

    def test_put_wrong_airport(self):
        data = {
            "name": "Port Lotniczy Warszawa-Modlin",
            "closest_big_city": "Warszawa",
            "iata_code": "BER",
            "country": "Polska",
        }
        response = self.client.put(
            f"/api/airport/{self.airport1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airport = Airport.objects.get(id=self.airport1.id)
        self.assertEqual(airport.iata_code, "WAW")
        self.assertEqual(airport.name, "Chopin Airport")
        self.assertEqual(airport.closest_big_city, "Warsaw")
        self.assertEqual(airport.country, "Poland")

    def test_patch_airport(self):
        data = {
            "name": "Billund Airport",
        }
        response = self.client.patch(
            f"/api/airport/{self.airport1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], data["name"])
        airport = Airport.objects.get(id=self.airport1.id)
        self.assertEqual(airport.closest_big_city, "Warsaw")
        self.assertEqual(airport.iata_code, "WAW")
        self.assertEqual(airport.country, "Poland")

    def test_patch_wrong_airport(self):
        data = {
            "iata_code": "BER"
        }
        response = self.client.patch(
            f"/api/airport/{self.airport1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        airport = Airport.objects.get(id=self.airport1.id)
        self.assertEqual(airport.iata_code, "WAW")

    def test_delete_airport(self):
        self.airport3 = Airport.objects.create(
            name="Václav Havel Airport Prague",
            closest_big_city="Prague",
            iata_code="PRG",
            country="Czechia",
        )
        response = self.client.delete(f"/api/airport/{self.airport3.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Airport.objects.filter(pk=self.airport3.pk).exists())
        self.assertEqual(Airport.objects.count(), 2)

    def test_delete_wrong_airport(self):
        response = self.client.delete("/api/airport/9/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Airport.objects.count(), 2)
