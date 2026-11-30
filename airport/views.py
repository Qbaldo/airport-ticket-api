from rest_framework.viewsets import ModelViewSet
from airport.models import (Airport,
                            AirplaneType,
                            Airplane)
from airport.serializers import (AirportSerializer,
                                 AirplaneTypeSerializer,
                                 AirplaneSerializer)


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
