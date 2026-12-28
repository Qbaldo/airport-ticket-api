from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APITestCase

from airport.models import (
    Airport,
    AirplaneType,
    Airplane,
    Route,
    Crew,
    Order,
    Ticket,
    Flight,
)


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
            carrier="LOT"
        )
        cls.route2 = Route.objects.create(
            source=cls.airport1,
            destination=cls.airport2,
            distance=1530,
            carrier="LOT"
        )
        cls.route3 = Route.objects.create(
            source=cls.airport1,
            destination=cls.airport1,
            distance=350,
            carrier="Wizz Air"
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
        departure_time = timezone.now() + timedelta(days=1)
        arrival_time = departure_time + timedelta(hours=2)
        cls.flight1 = Flight.objects.create(
            route=cls.route1,
            airplane=cls.airplane1,
            departure_time=departure_time,
            arrival_time=arrival_time,
        )
        cls.ticket1 = Ticket.objects.create(
            row=10,
            seat=4,
            flight=cls.flight1,
            order=cls.order1,
        )
        cls.ticket2 = Ticket.objects.create(
            row=8,
            seat=4,
            flight=cls.flight1,
            order=cls.order2,
        )
        cls.flight1.crew.add(cls.crew1, cls.crew2)
