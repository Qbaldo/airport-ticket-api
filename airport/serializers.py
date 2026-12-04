from rest_framework import serializers
from .models import (Airport,
                     Airplane,
                     AirplaneType,
                     Route,
                     Crew,
                     Flight,
                     Order,
                     Ticket)


class AirportSerializer(serializers.ModelSerializer):

    class Meta:
        model = Airport
        fields = "__all__"


class AirplaneSerializer(serializers.ModelSerializer):

    class Meta:
        model = Airplane
        fields = "__all__"


class AirplaneTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = AirplaneType
        fields = "__all__"


class RouteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Route
        fields = "__all__"


class CrewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Crew
        fields = "__all__"


class FlightSerializer(serializers.ModelSerializer):
    def validate(self, attrs):
        departure_time = attrs.get("departure_time")
        arrival_time = attrs.get("arrival_time")
        if departure_time is None and self.instance:
            departure_time = self.instance.departure_time
        if arrival_time is None and self.instance:
            arrival_time = self.instance.arrival_time

        if arrival_time <= departure_time:
            raise serializers.ValidationError(
                "Arrival time must be later than departure time"
            )

        return attrs

    class Meta:
        model = Flight
        fields = "__all__"


class OrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = '__all__'


class TicketSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ticket
        fields = '__all__'
