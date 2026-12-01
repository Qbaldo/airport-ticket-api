from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework import status

from airport.models import (Airport,
                            AirplaneType,
                            Airplane,
                            Route,
                            Crew, Order, )


class BaseViewsTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username="testuser",
            password="testpassword"
        )
        cls.user2 = get_user_model().objects.create(
            username="testuser2",
            password="testpassword"
        )

        cls.airport1 = Airport.objects.create(
            name="Chopin Airport",
            closest_big_city="Warsaw",
            iata_code="WAW",
            country="Poland"
        )
        cls.airport2 = Airport.objects.create(
            name="Berlin Brandenburg",
            closest_big_city="Berlin",
            iata_code="BER",
            country="Germany"
        )
        cls.airplane_type1 = AirplaneType.objects.create(
            manufacturer="Boeing",
            model="737-800"
        )
        cls.airplane_type2 = AirplaneType.objects.create(
            manufacturer="Boeing",
            model="737-900"
        )
        cls.airplane_type3 = AirplaneType.objects.create(
            manufacturer="Airbus",
            model="A320"
        )
        cls.airplane1 = Airplane.objects.create(
            name="SF-KEJ",
            rows=30,
            seats_in_row=4,
            airplane_type=cls.airplane_type1,
        )
        cls.airplane2 = Airplane.objects.create(
            name="SF-CWT",
            rows=20,
            seats_in_row=6,
            airplane_type=cls.airplane_type2,
        )
        cls.route1 = Route.objects.create(
            source=cls.airport2,
            destination=cls.airport1,
            distance=1200,
        )
        cls.route2 = Route.objects.create(
            source=cls.airport1,
            destination=cls.airport2,
            distance=1530,
        )
        cls.route3 = Route.objects.create(
            source=cls.airport1,
            destination=cls.airport1,
            distance=350
        )
        cls.crew1 = Crew.objects.create(
            first_name="Jan",
            last_name="Kowalski",
        )
        cls.crew2 = Crew.objects.create(
            first_name="Kamil",
            last_name="Nowak",
        )
        cls.order1 = Order.objects.create(
            user=cls.user,
        )
        cls.order2 = Order.objects.create(
            user=cls.user,
        )


class AirportViewsTest(BaseViewsTest):
    def test_get_airport_list(self):
        response = self.client.get("/api/airport/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([
            airport["iata_code"] for airport in response.data],
            ["WAW", "BER"])
        self.assertEqual(len(response.data), 2)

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
            [airport["iata_code"] for airport in response.data],
            ["BER"])
        self.assertEqual(len(response.data), 1)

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
        response = self.client.delete(f"/api/airport/{self.airport1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Airport.objects.filter(pk=self.airport1.pk).exists())
        self.assertEqual(Airport.objects.count(), 1)

    def test_delete_wrong_airport(self):
        response = self.client.delete("/api/airport/9/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Airport.objects.count(), 2)


class AirplaneTypeViewsTest(BaseViewsTest):
    def test_get_airplane_type_list(self):
        response = self.client.get("/api/airplane_type/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([
            airplane_type["model"] for airplane_type in response.data],
            ["737-800", "737-900", "A320"])
        self.assertEqual(len(response.data), 3)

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


class AirplaneViewsTest(BaseViewsTest):

    def test_get_airplane_list(self):
        response = self.client.get("/api/airplane/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [airplane["name"] for airplane in response.data],
            ["SF-KEJ", "SF-CWT"])

    def test_get_airplane_detail(self):
        response = self.client.get("/api/airplane/1/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.airplane1.id)

    def test_get_airplane_list_by_type(self):
        response = self.client.get("/api/airplane/?airplane_type=1")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        airplane_names = [data["name"] for data in response.data]
        self.assertEqual(airplane_names, ["SF-KEJ"])
        self.assertEqual(len(airplane_names), 1)

    def test_get_wrong_airplane_detail(self):
        response = self.client.get("/api/airplane/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Airplane.objects.count(), 2)

    def test_post_airplane(self):
        data = {
            "name": "AS-KEJ",
            "rows": 20,
            "seats_in_row": 2,
            "airplane_type": 3,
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
            "airplane_type": 2,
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
        self.assertEqual(airplane.airplane_type.id, data["airplane_type"])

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
        response = self.client.delete(f"/api/airplane/{self.airplane1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Airplane.objects.filter
            (pk=self.airplane1.pk).exists())
        self.assertEqual(Airplane.objects.count(), 1)

    def test_delete_wrong_airplane(self):
        response = self.client.delete("/api/airplane/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Airplane.objects.count(), 2)


class RouteViewSetTests(BaseViewsTest):

    def test_get_route_list(self):
        response = self.client.get("/api/route/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [route["distance"] for route in response.data],
            [1200, 1530, 350]
        )

    def test_get_route_detail(self):
        response = self.client.get("/api/route/1/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["distance"], 1200)
        self.assertEqual(response.data["destination"], 1)
        self.assertEqual(response.data["source"], 2)

    def test_get_wrong_route_detail(self):
        response = self.client.get("/api/route/99/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Route.objects.count(), 3)

    def test_filter_routes(self):
        response = self.client.get("/api/route/?source=1&destination=2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [route["distance"] for route in response.data],
            [1530])
        self.assertEqual(len(response.data), 1)

        response = self.client.get("/api/route/?destination=1")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [route["distance"] for route in response.data],
            [1200, 350])
        self.assertEqual(len(response.data), 2)

        response = self.client.get("/api/route/?source=2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            [route["distance"] for route in response.data],
            [1200])
        self.assertEqual(len(response.data), 1)

    def test_post_route(self):
        data = {
            "source": 2,
            "destination": 2,
            "distance": 640,
        }
        response = self.client.post("/api/route/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["source"], data["source"])
        self.assertEqual(response.data["destination"], data["destination"])
        self.assertEqual(response.data["distance"], data["distance"])

    def test_post_wrong_route(self):
        data = {
            "source": 6,
            "destination": 8,
            "distance": 2640,
        }
        response = self.client.post("/api/route/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Route.objects.count(), 3)

    def test_put_route(self):
        data = {
            "source": 2,
            "destination": 2,
            "distance": 640,
        }
        response = self.client.put(
            f"/api/route/{self.route1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["source"], data["source"])
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, 2)
        self.assertEqual(route.destination.id, 2)
        self.assertEqual(route.distance, 640)

    def test_put_wrong_route(self):
        data = {
            "source": 7,
            "destination": 20,
            "distance": 640,
        }
        response = self.client.put(
            f"/api/route/{self.route1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.source.id, 2)
        self.assertEqual(route.destination.id, 1)
        self.assertEqual(route.distance, 1200)

    def test_patch_route(self):
        data = {
            "distance": 5240,
        }
        response = self.client.patch(
            f"/api/route/{self.route1.id}/",
            data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["distance"], data["distance"])
        route = Route.objects.get(id=self.route1.id)
        self.assertEqual(route.distance, 5240)
        self.assertEqual(route.destination.id, 1)
        self.assertEqual(route.source.id, 2)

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
        self.assertEqual(route.destination.id, 1)
        self.assertEqual(route.source.id, 2)

    def test_delete_route(self):
        response = self.client.delete(f"/api/route/{self.route1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Route.objects.filter(pk=self.route1.pk).exists()
        )
        self.assertEqual(Route.objects.count(), 2)

    def test_delete_wrong_route(self):
        response = self.client.delete("/api/route/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Route.objects.count(), 3)


class CrewViewTest(BaseViewsTest):
    def test_get_crew_list(self):
        response = self.client.get("/api/crew/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual([
            crew["first_name"] for crew in response.data],
            ["Jan", "Kamil"])

    def test_get_crew_detail(self):
        response = self.client.get("/api/crew/1/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Jan")
        self.assertEqual(response.data["last_name"], "Kowalski")

    def test_get_crew_wrong_detail(self):
        response = self.client.get("/api/crew/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_crew(self):
        data = {
            "first_name": "Olgierd",
            "last_name": "Jarocky",
        }
        response = self.client.post("/api/crew/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["first_name"], "Olgierd")
        self.assertEqual(response.data["last_name"], "Jarocky")
        self.assertEqual(Crew.objects.count(), 3)

    def test_post_wrong_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.post("/api/crew/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.data["last_name"][0],
            "This field is required.")
        self.assertEqual(Crew.objects.count(), 2)

    def test_put_crew(self):
        data = {
            "first_name": "Olgierd",
            "last_name": "Jarocky",
        }
        response = self.client.put(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Olgierd")
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Olgierd")
        self.assertEqual(crew.last_name, "Jarocky")

    def test_put_wrong_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.put(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Jan")
        self.assertEqual(crew.last_name, "Kowalski")

    def test_patch_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.patch(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Olgierd")
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Olgierd")
        self.assertEqual(crew.last_name, "Kowalski")

    def test_patch_wrong_crew(self):
        data = {
            "first_name": "A" * 101,
            "last_name": "Jarocky",
        }
        response = self.client.patch(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Jan")
        self.assertEqual(crew.last_name, "Kowalski")

    def test_delete_crew(self):
        response = self.client.delete(f"/api/crew/{self.crew1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Crew.objects.filter(pk=self.crew1.pk).exists()
        )
        self.assertEqual(Crew.objects.count(), 1)

    def test_delete_wrong_crew(self):
        response = self.client.delete("/api/crew/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Crew.objects.count(), 2)


class OrderViewTest(BaseViewsTest):
    def test_get_order_list(self):
        response = self.client.get("/api/order/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual([
            order["user"] for order in response.data],
            [self.user.id, self.user.id])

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
