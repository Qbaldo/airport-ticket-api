from rest_framework.viewsets import ModelViewSet
from airport.models import (Airport,
                            AirplaneType,
                            Airplane,
                            Route,
                            Crew,
                            Order)
from airport.serializers import (AirportSerializer,
                                 AirplaneTypeSerializer,
                                 AirplaneSerializer,
                                 RouteSerializer,
                                 CrewSerializer,
                                 OrderSerializer)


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


class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
