from rest_framework.viewsets import ModelViewSet
from airport.models import (Airport,
                            AirplaneType)
from airport.serializers import (AirportSerializer,
                                 AirplaneTypeSerializer)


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
