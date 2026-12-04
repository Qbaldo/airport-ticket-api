from rest_framework.viewsets import ModelViewSet
from rest_framework import mixins, viewsets
from airport.models import (
    Airport,
    AirplaneType,
    Airplane,
    Route,
    Crew,
    Order,
    Ticket,
    Flight)
from airport.serializers import (
    AirportSerializer,
    AirplaneTypeSerializer,
    AirplaneSerializer,
    RouteSerializer,
    CrewSerializer,
    OrderSerializer,
    TicketSerializer,
    FlightSerializer
)


class AirportViewSet(ModelViewSet):
    queryset = Airport.objects.all()
    serializer_class = AirportSerializer

    def get_queryset(self):
        country = self.request.query_params.get('country')
        if country:
            return Airport.objects.filter(country=country)
        return Airport.objects.all()


class AirplaneTypeViewSet(ModelViewSet):
    queryset = AirplaneType.objects.all()
    serializer_class = AirplaneTypeSerializer


class AirplaneViewSet(ModelViewSet):
    queryset = Airplane.objects.all()
    serializer_class = AirplaneSerializer

    def get_queryset(self):
        airplane_type = self.request.query_params.get('airplane_type')
        if airplane_type:
            return Airplane.objects.filter(airplane_type=airplane_type)
        return Airplane.objects.all()


class RouteViewSet(ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer

    def get_queryset(self):
        source = self.request.query_params.get("source")
        destination = self.request.query_params.get("destination")
        queryset = Route.objects.all()
        if source:
            queryset = queryset.filter(source=source)
        if destination:
            queryset = queryset.filter(destination=destination)

        return queryset


class CrewViewSet(ModelViewSet):
    queryset = Crew.objects.all()
    serializer_class = CrewSerializer


class OrderViewSet(
    mixins.CreateModelMixin,
    viewsets.ReadOnlyModelViewSet,
):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class TicketViewSet(
    mixins.CreateModelMixin,
    viewsets.ReadOnlyModelViewSet,
):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

    def get_queryset(self):
        order = self.request.query_params.get("order")
        queryset = Ticket.objects.all()
        if order:
            queryset = queryset.filter(order=order)
        return queryset


class FlightViewSet(ModelViewSet):
    queryset = Flight.objects.all()
    serializer_class = FlightSerializer

    def get_queryset(self):
        route = self.request.query_params.get("route")
        airplane = self.request.query_params.get("airplane")
        departure_date = self.request.query_params.get("departure_time")
        arrival_date = self.request.query_params.get("arrival_time")
        queryset = Flight.objects.all()
        if route:
            queryset = queryset.filter(route=route)
        if airplane:
            queryset = queryset.filter(airplane=airplane)
        if departure_date:
            queryset = queryset.filter(departure_time_date=departure_date)
        if arrival_date:
            queryset = queryset.filter(arrival_time_date=arrival_date)
        return queryset
