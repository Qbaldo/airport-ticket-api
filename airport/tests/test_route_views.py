from airport.tests.base import BaseViewsTest
from airport.models import Route
from rest_framework import status


class RouteViewSetTests(BaseViewsTest):

    def test_get_route_list(self):
        response = self.client.get("/api/route/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(
            [route["distance"] for route in response.data["results"]],
            [1200, 1530, 350]
        )
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 3)

    def test_get_route_detail(self):
        response = self.client.get("/api/route/1/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["distance"], 1200)
        self.assertEqual(response.data["destination"], 1)
        self.assertEqual(response.data["source"], 2)
        self.assertEqual(response.data["carrier"], "LOT")

    def test_get_wrong_route_detail(self):
        response = self.client.get("/api/route/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Route.objects.count(), 3)

    def test_filter_routes(self):
        response = self.client.get("/api/route/?source=1&destination=2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [route["distance"] for route in response.data["results"]],
            [1530])
        self.assertEqual(response.data["count"], 1)

        response = self.client.get("/api/route/?destination=1")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(
            [route["distance"] for route in response.data["results"]],
            [1200, 350])

        self.assertEqual(response.data["count"], 2)

        response = self.client.get("/api/route/?source=2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(
            [route["distance"] for route in response.data["results"]],
            [1200])
        self.assertEqual(response.data["count"], 1)

    def test_post_route(self):
        data = {
            "source": self.airport2.id,
            "destination": self.airport2.id,
            "distance": 640,
            "carrier": "Wizz Air",
        }
        response = self.client.post("/api/route/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["source"], data["source"])
        self.assertEqual(response.data["destination"], data["destination"])
        self.assertEqual(response.data["distance"], data["distance"])
        self.assertEqual(response.data["carrier"], data["carrier"])

    def test_post_not_unique_route_data(self):
        data = {
            "source": self.airport1.id,
            "destination": self.airport1.id,
            "distance": 640,
            "carrier": "Wizz Air",
        }
        response = self.client.post("/api/route/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Route.objects.count(), 3)

    def test_post_wrong_route(self):
        data = {
            "source": 6,
            "destination": 8,
            "distance": 2640,
            "carrier": "Wizz Air",
        }
        response = self.client.post("/api/route/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Route.objects.count(), 3)

    def test_put_route(self):
        data = {
            "source": self.airport2.id,
            "destination": self.airport2.id,
            "distance": 640,
            "carrier": "Wizz Air",
        }
        response = self.client.put(
            f"/api/route/{self.route1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["source"], data["source"])
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, self.airport2.id)
        self.assertEqual(route.destination.id, self.airport2.id)
        self.assertEqual(route.distance, 640)
        self.assertEqual(route.carrier, "Wizz Air")

    def test_put_wrong_route(self):
        data = {
            "source": 7,
            "destination": 20,
            "distance": 640,
            "carrier": "Wizz Air",
        }
        response = self.client.put(
            f"/api/route/{self.route1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, self.airport2.id)
        self.assertEqual(route.destination.id, self.airport1.id)
        self.assertEqual(route.distance, 1200)
        self.assertEqual(route.carrier, "LOT")

    def test_put_not_unique_route(self):
        data = {
            "source": self.airport1.id,
            "destination": self.airport2.id,
            "distance": 640,
            "carrier": "LOT",
        }
        response = self.client.put(
            f"/api/route/{self.route1.id}/",
            data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, self.airport2.id)
        self.assertEqual(route.destination.id, self.airport1.id)
        self.assertEqual(route.distance, 1200)
        self.assertEqual(route.carrier, "LOT")

    def test_patch_route(self):
        data = {
            "distance": 5240,
            "carrier": "Wizz Air",
        }
        response = self.client.patch(
            f"/api/route/{self.route1.id}/",
            data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["distance"], data["distance"])
        self.assertEqual(response.data["carrier"], data["carrier"])
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.distance, 5240)
        self.assertEqual(route.destination.id, self.airport1.id)
        self.assertEqual(route.source.id, self.airport2.id)

    def test_patch_wrong_route(self):
        data = {
            "source": 4,
        }
        response = self.client.patch(
            f"/api/route/{self.route1.id}/",
            data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.distance, 1200)
        self.assertEqual(route.destination.id, self.airport1.id)
        self.assertEqual(route.source.id, self.airport2.id)

    def test_patch_not_unique_route_data(self):
        data = {
            "source": self.airport1.id,
            "destination": self.airport2.id,
            "carrier": "LOT"
        }
        response = self.client.patch(
            f"/api/route/{self.route1.id}/",
            data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, self.airport2.id)
        self.assertEqual(route.destination.id, self.airport1.id)
        self.assertEqual(route.distance, 1200)
        self.assertEqual(route.carrier, "LOT")

    def test_delete_route(self):
        self.route4 = Route.objects.create(
            source=self.airport1,
            destination=self.airport2,
            distance=640,
            carrier="Wizz Air",
        )
        response = self.client.delete(f"/api/route/{self.route4.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Route.objects.filter(pk=self.route4.pk).exists()
        )
        self.assertEqual(Route.objects.count(), 3)

    def test_delete_wrong_route(self):
        response = self.client.delete("/api/route/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Route.objects.count(), 3)
