from datetime import timedelta, datetime

from django.utils import timezone

from airport.models import Flight
from airport.tests.base import BaseViewsTest

from rest_framework import status


class FlightViewsTest(BaseViewsTest):

    def test_get_flight_list(self):
        response = self.client.get("/api/flight/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual([
            flight["id"] for flight in response.data["results"]],
            [self.flight1.id])
        self.assertEqual(len(response.data["results"]), 1)
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 1)

    def test_get_flight_detail(self):
        response = self.client.get(f"/api/flight/{self.flight1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.flight1.id)

    def test_get_wrong_flight(self):
        response = self.client.get("/api/flight/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_flight(self):
        departure_time = timezone.now() + timedelta(hours=1)
        arrival_time = departure_time + timedelta(hours=2)

        data = {
            "route": self.route1.id,
            "airplane": self.airplane1.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "crew": [1, 2]
        }
        response = self.client.post("/api/flight/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Flight.objects.count(), 2)
        self.assertEqual(response.data["route"], self.route1.id)

    def test_post_wrong_flight(self):
        departure_time = timezone.now() + timedelta(hours=1)
        arrival_time = departure_time + timedelta(hours=2)
        data = {
            "route": 66,
            "airplane": self.airplane1.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
        }
        response = self.client.post("/api/flight/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Flight.objects.count(), 1)

    def test_post_wrong_date_flight(self):
        arrival_time = timezone.now() + timedelta(hours=1)
        departure_time = arrival_time + timedelta(hours=2)
        data = {
            "route": self.route1.id,
            "airplane": self.airplane1.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
        }
        response = self.client.post("/api/flight/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Flight.objects.count(), 1)

    def test_put_flight(self):
        departure_time = timezone.now() + timedelta(hours=2)
        arrival_time = departure_time + timedelta(hours=2)
        data = {
            "route": self.route2.id,
            "airplane": self.airplane2.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "crew": [self.crew1.id]
        }

        response = self.client.put(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, response.data["route"])
        self.assertEqual(flight.airplane.id, response.data["airplane"])
        self.assertEqual(
            flight.departure_time,
            datetime.fromisoformat(
                response.data["departure_time"].replace("Z", "+00:00")))
        self.assertEqual(
            flight.arrival_time,
            datetime.fromisoformat(
                response.data["arrival_time"].replace("Z", "+00:00")))
        self.assertCountEqual(
            [crew for crew in flight.crew.values_list("id", flat=True)],
            [self.crew1.id])

    def test_put_wrong_date_flight(self):
        arrival_time = timezone.now() + timedelta(hours=1)
        departure_time = arrival_time + timedelta(hours=2)
        data = {
            "route": self.route2.id,
            "airplane": self.airplane2.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "crew": [self.crew1.id],
        }
        response = self.client.put(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, self.route1.id)
        self.assertEqual(flight.airplane.id, self.airplane1.id)
        self.assertEqual(flight.departure_time, self.flight1.departure_time)
        self.assertEqual(flight.arrival_time, self.flight1.arrival_time)
        self.assertCountEqual(
            [crew for crew in flight.crew.values_list("id", flat=True)],
            [self.crew1.id, self.crew2.id])

    def test_put_wrong_flight(self):
        departure_time = timezone.now() + timedelta(hours=1)
        arrival_time = departure_time + timedelta(hours=2)
        data = {
            "route": 7,
            "airplane": self.airplane2.id,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "crew": [self.crew1.id]
        }
        response = self.client.put(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, self.route1.id)
        self.assertEqual(flight.airplane.id, self.airplane1.id)
        self.assertEqual(flight.departure_time, self.flight1.departure_time)
        self.assertEqual(flight.arrival_time, self.flight1.arrival_time)
        self.assertCountEqual(
            flight.crew.values_list("id", flat=True),
            [self.crew1.id, self.crew2.id])

    def test_patch_flight(self):
        arrival_time = timezone.now() + timedelta(days=56)
        data = {
            "route": self.route2.id,
            "airplane": self.airplane2.id,
            "arrival_time": arrival_time,
        }
        response = self.client.patch(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, self.route2.id)
        self.assertEqual(flight.airplane.id, self.airplane2.id)
        self.assertEqual(flight.departure_time, self.flight1.departure_time)
        self.assertEqual(flight.arrival_time, arrival_time)
        self.assertCountEqual(
            flight.crew.values_list("id", flat=True),
            [self.crew1.id, self.crew2.id])

    def test_patch_wrong_date_flight(self):
        data = {
            "route": self.route2.id,
            "airplane": self.airplane2.id,
            "departure_time": self.flight1.arrival_time,
        }
        response = self.client.patch(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, self.route1.id)
        self.assertEqual(flight.airplane.id, self.airplane1.id)
        self.assertEqual(flight.departure_time, self.flight1.departure_time)
        self.assertEqual(flight.arrival_time, self.flight1.arrival_time)
        self.assertCountEqual(
            flight.crew.values_list("id", flat=True),
            [self.crew1.id, self.crew2.id])

    def test_patch_wrong_flight(self):
        data = {
            "route": 7,
        }
        response = self.client.patch(
            f"/api/flight/{self.flight1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        flight = Flight.objects.get(pk=self.flight1.id)
        self.assertEqual(flight.route.id, self.route1.id)
        self.assertEqual(flight.airplane.id, self.airplane1.id)
        self.assertEqual(flight.departure_time, self.flight1.departure_time)
        self.assertEqual(flight.arrival_time, self.flight1.arrival_time)
        self.assertCountEqual(
            flight.crew.values_list("id", flat=True),
            [self.crew1.id, self.crew2.id])

    def test_delete_flight(self):
        self.flight2 = Flight.objects.create(
            route=self.route2,
            airplane=self.airplane2,
            departure_time=self.flight1.departure_time,
            arrival_time=self.flight1.arrival_time,
        )
        self.flight2.crew.add(self.crew1, self.crew2)
        self.assertEqual(Flight.objects.all().count(), 2)
        response = self.client.delete(f"/api/flight/{self.flight2.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        flight = Flight.objects.all()
        self.assertEqual(flight.count(), 1)
