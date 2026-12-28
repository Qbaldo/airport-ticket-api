from django.conf import settings
from django.db import models


class Airport(models.Model):
    name = models.CharField(max_length=100)
    closest_big_city = models.CharField(max_length=100)
    iata_code = models.CharField(max_length=3, unique=True)
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.iata_code}, {self.name} - {self.country}"


class AirplaneType(models.Model):
    manufacturer = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["manufacturer", "model"],
                name="unique_manufacturer_model",
            )
        ]

    def __str__(self):
        return f"{self.manufacturer} {self.model}"


class Airplane(models.Model):
    name = models.CharField(max_length=100)
    rows = models.IntegerField()
    seats_in_row = models.IntegerField()
    airplane_type = models.ForeignKey(
        AirplaneType,
        on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.name} - {self.rows} x {self.seats_in_row}"


class Route(models.Model):
    source = models.ForeignKey(
        Airport,
        on_delete=models.CASCADE,
        related_name="source_routes")
    destination = models.ForeignKey(
        Airport,
        on_delete=models.CASCADE,
        related_name="destination_routes")
    distance = models.IntegerField()
    carrier = models.CharField(max_length=100)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["source", "destination", "carrier"],
                name="unique_source_destination_carrier",
            )
        ]

    def __str__(self):
        return (
            f"{self.carrier} | "
            f"{self.source.iata_code} → {self.destination.iata_code}"
        )


class Crew(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Flight(models.Model):
    route = models.ForeignKey(
        Route,
        on_delete=models.PROTECT,
        related_name="flights")
    airplane = models.ForeignKey(
        Airplane,
        on_delete=models.PROTECT,
        related_name="flights")
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    crew = models.ManyToManyField(Crew, related_name="flights")

    def __str__(self):
        return (f"{self.route.source.iata_code}"
                f" → {self.route.destination.iata_code}"
                f" | {self.departure_time.strftime("%Y-%m-%d %H:%M")}")


class Order(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT)


class Ticket(models.Model):
    row = models.IntegerField()
    seat = models.IntegerField()
    flight = models.ForeignKey(
        Flight,
        on_delete=models.PROTECT,
        related_name="tickets")
    order = models.ForeignKey(
        Order,
        on_delete=models.PROTECT,
        related_name="tickets")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["flight", "row", "seat"],
                name="unique_seat_per_flight",
            )
        ]
