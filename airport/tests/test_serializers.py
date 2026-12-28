from datetime import datetime, timezone
from django.test import TestCase
from django.contrib.auth import get_user_model
from airport.models import (Airport,
                            AirplaneType,
                            Airplane,
                            Crew,
                            Route,
                            Order,
                            Ticket,
                            Flight,)

from airport.serializers import (
    AirportSerializer,
    AirplaneTypeSerializer,
    AirplaneSerializer,
    CrewSerializer,
    RouteSerializer,
    OrderSerializer,
    TicketSerializer,
    FlightSerializer,
)


class BaseSerializerTestCase():
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.user = User.objects.create_user(
            username="testuser",
            password="testpassword123",
        )

        cls.airport = Airport.objects.create(
            name="Chopin Airport",
            closest_big_city="Warsaw",
            iata_code="WAW",
            country="Poland"
        )

        cls.airplane_type = AirplaneType.objects.create(
            manufacturer="Boeing",
            model="737-800"
        )

        cls.airplane = Airplane.objects.create(
            name="SL-WXP",
            rows=32,
            seats_in_row=6,
            airplane_type=cls.airplane_type,
        )

        cls.crew = Crew.objects.create(
            first_name="Jan",
            last_name="Kowalski",
        )

        cls.route = Route.objects.create(
            source=cls.airport,
            destination=cls.airport,
            distance=3500,
            carrier="LOT",
        )

        cls.order = Order.objects.create(
            created="2026-06-08",
            user=cls.user,
        )

        cls.flight = Flight.objects.create(
            route=cls.route,
            airplane=cls.airplane,
            departure_time=datetime(2026, 6, 8, 10, 30, tzinfo=timezone.utc),
            arrival_time=datetime(2026, 6, 8, 12, 35, tzinfo=timezone.utc),
        )
        cls.flight.crew.add(cls.crew)

        cls.ticket = Ticket.objects.create(
            row=5,
            seat=2,
            flight=cls.flight,
            order=cls.order,
        )


class AirportSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_airport_serialization(self):
        serializer = AirportSerializer(self.airport)
        self.assertEqual(serializer.data, {
            "id": self.airport.id,
            "name": self.airport.name,
            "closest_big_city": self.airport.closest_big_city,
            "iata_code": self.airport.iata_code,
            "country": self.airport.country,

        })

    def test_airport_deserialization(self):
        data = {
            "name": "Modlin Airport",
            "closest_big_city": "Warsaw",
            "iata_code": "WMI",
            "country": "Poland",
        }

        serializer = AirportSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["iata_code"], "WMI")

        airport = serializer.save()
        self.assertEqual(airport.iata_code, "WMI")
        self.assertIsNotNone(airport.id)

    def test_airport_invalid_data(self):
        data = {
            "name": "Modlin Airport",
            "closest_big_city": "Warsaw",
            "iata_code": "WAW",
            "country": "Poland",
        }
        serializer = AirportSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("iata_code", serializer.errors)


class AirplaneTypeSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_airplane_type_serialization(self):
        serializer = AirplaneTypeSerializer(self.airplane_type)
        self.assertEqual(serializer.data, {
            "id": self.airplane_type.id,
            "manufacturer": self.airplane_type.manufacturer,
            "model": self.airplane_type.model,
        })

    def test_airplane_type_deserialization(self):
        data = {
            "manufacturer": "Airbus",
            "model": "A350",
        }

        serializer = AirplaneTypeSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["model"], "A350")

        airplane_type = serializer.save()
        self.assertEqual(airplane_type.model, "A350")
        self.assertIsNotNone(airplane_type.id)

    def test_airplane_type_invalid_data(self):
        data = {
            "manufacturer": "Boeing",
            "model": "737-800",
        }
        serializer = AirplaneTypeSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("non_field_errors", serializer.errors)


class AirplaneSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_airplane_serialization(self):
        serializer = AirplaneSerializer(self.airplane)
        self.assertEqual(serializer.data, {
            "id": self.airplane.id,
            "name": self.airplane.name,
            "rows": self.airplane.rows,
            "seats_in_row": self.airplane.seats_in_row,
            "airplane_type": self.airplane.airplane_type.id,

        })

    def test_airplane_deserialization(self):
        data = {
            "name": "SL-BRD",
            "rows": 28,
            "seats_in_row": 4,
            "airplane_type": self.airplane.airplane_type.id,
        }

        serializer = AirplaneSerializer(data=data)

        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["name"], "SL-BRD")

        airplane = serializer.save()
        self.assertEqual(airplane.name, "SL-BRD")
        self.assertIsNotNone(airplane.id)

    def test_airplane_invalid_data(self):
        data = {
            "name": "SL-BRD",
            "rows": 28,
            "seats_in_row": 4,
            "airplane_type": 9999,
        }
        serializer = AirplaneSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("airplane_type", serializer.errors)


class CrewSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_crew_serialization(self):
        serializer = CrewSerializer(self.crew)
        self.assertEqual(serializer.data, {
            "id": self.crew.id,
            "first_name": self.crew.first_name,
            "last_name": self.crew.last_name,

        })

    def test_crew_deserialization(self):
        data = {
            "first_name": "Daniel",
            "last_name": "Gwint",

        }
        serializer = CrewSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["first_name"], "Daniel")
        crew = serializer.save()
        self.assertEqual(crew.first_name, "Daniel")
        self.assertIsNotNone(crew.id)


class RouteSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_route_serialization(self):
        serializer = RouteSerializer(self.route)
        self.assertEqual(serializer.data, {
            "id": self.route.id,
            "source": self.route.source.id,
            "destination": self.route.destination.id,
            "distance": self.route.distance,
            "carrier": self.route.carrier,

        })

    def test_route_deserialization(self):
        data = {
            "source": self.route.source.id,
            "destination": self.route.destination.id,
            "distance": 4800,
            "carrier": "Wizz Air",
        }
        serializer = RouteSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["distance"], 4800)
        self.assertEqual(serializer.validated_data["carrier"], "Wizz Air")

        route = serializer.save()
        self.assertEqual(route.distance, 4800)
        self.assertEqual(route.carrier, "Wizz Air")
        self.assertIsNotNone(route.id)

    def test_route_not_unique_data(self):
        data = {
            "source": self.route.source.id,
            "destination": self.route.destination.id,
            "distance": 3500,
            "carrier": "LOT",
        }
        serializer = RouteSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("non_field_errors", serializer.errors.keys())

    def test_route_missing_data(self):
        data = {
            "source": self.route.source.id,
            "destination": self.route.destination.id,
            "distance": 4800,
        }
        serializer = RouteSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("carrier", serializer.errors)

    def test_route_invalid_data(self):
        data = {
            "source": 666666,
            "destination": 666666,
            "distance": 4,
            "carrier": "5555",

        }
        serializer = RouteSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("source", serializer.errors)
        self.assertIn("destination", serializer.errors)


class OrderSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_order_serialization(self):
        serializer = OrderSerializer(self.order)
        self.assertEqual(serializer.data["user"], self.order.user.id)
        self.assertEqual(
            serializer.data["created"],
            self.order.created.isoformat().replace("+00:00", "Z"),
        )

    def test_order_deserialization(self):
        data = {

            "user": self.order.user.id,
        }
        serializer = OrderSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["user"], self.order.user)
        order = serializer.save()
        self.assertEqual(order.user, self.order.user)
        self.assertIsNotNone(order.id,)

    def test_order_invalid_data(self):
        data = {
            "created": "December",
            "user": "Billy Kebab",
        }
        serializer = OrderSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("user", serializer.errors)


class FlightSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_flight_serialization(self):
        serializer = FlightSerializer(self.flight)
        self.assertEqual(serializer.data, {
            "id": self.flight.id,
            "route": self.flight.route.id,
            "airplane": self.flight.airplane.id,
            "departure_time": (
                self.flight.departure_time.
                isoformat().
                replace("+00:00", "Z")
            ),
            "arrival_time": (
                self.flight.arrival_time
                .isoformat()
                .replace("+00:00", "Z")
            ),
            "crew": [self.crew.id],
        })

    def test_flight_deserialization(self):
        data = {
            "route": self.flight.route.id,
            "airplane": self.flight.airplane.id,
            "departure_time": datetime(
                2026,
                6,
                12,
                9,
                30,
                tzinfo=timezone.utc
            ),
            "arrival_time": datetime(
                2026,
                6,
                13,
                8,
                30,
                tzinfo=timezone.utc
            ),
            "crew": [self.crew.id],
        }

        serializer = FlightSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(
            serializer.validated_data["departure_time"],
            datetime(2026, 6, 12, 9, 30, tzinfo=timezone.utc)
        )
        self.assertEqual(
            serializer.validated_data["arrival_time"],
            datetime(2026, 6, 13, 8, 30, tzinfo=timezone.utc)
        )
        flight = serializer.save()
        self.assertEqual(flight.airplane, self.flight.airplane)
        self.assertEqual(list(flight.crew.all()), list(self.flight.crew.all()))
        self.assertIsNotNone(flight.id)

    def test_flight_invalid_data(self):
        data = {
            "route": self.flight.route.id,
            "airplane": self.flight.airplane.id,
            "departure_time": datetime(
                2026,
                6,
                12,
                9,
                30,
                tzinfo=timezone.utc),
            "arrival_time": "datetime(2026, 6, 13, 8, 30)",
            "crew": ["Johny Bug"],
        }
        serializer = FlightSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("arrival_time", serializer.errors)
        self.assertIn("crew", serializer.errors)


class TicketSerializerTestCase(BaseSerializerTestCase, TestCase):
    def test_ticket_serialization(self):
        serializer = TicketSerializer(self.ticket)
        self.assertEqual(serializer.data, {
            "id": self.ticket.id,
            "row": self.ticket.row,
            "seat": self.ticket.seat,
            "flight": self.ticket.flight.id,
            "order": self.ticket.order.id,
        })

    def test_ticket_deserialization(self):
        data = {
            "row": 5,
            "seat": 6,
            "flight": self.ticket.flight.id,
            "order": self.ticket.order.id,
        }
        serializer = TicketSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data["row"], 5)
        self.assertEqual(serializer.validated_data["seat"], 6)
        self.assertEqual(
            serializer.validated_data["flight"],
            self.ticket.flight
        )
        self.assertEqual(
            serializer.validated_data["order"],
            self.ticket.order
        )
        ticket = serializer.save()
        self.assertEqual(ticket.order, self.ticket.order)
        self.assertIsNotNone(ticket.id,)

    def test_ticket_invalid_data(self):
        data = {
            "row": "Bug",
            "seat": "Johny",
            "flight": 888,
            "order": 9999,
        }
        serializer = TicketSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("row", serializer.errors)
        self.assertIn("seat", serializer.errors)
        self.assertIn("flight", serializer.errors)
        self.assertIn("order", serializer.errors)

    def test_ticket_duplicate_seat(self):
        data = {
            "row": self.ticket.row,
            "seat": self.ticket.seat,
            "flight": self.ticket.flight.id,
            "order": self.ticket.order.id,
        }
        serializer = TicketSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("non_field_errors", serializer.errors)
