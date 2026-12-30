from rest_framework import mixins
from rest_framework.decorators import api_view
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from config.serializers import RegistrationSerializer


@api_view(["GET"])
def api_root(request):
    return Response({
        "message": "Airport Ticket API",
        "version": "0.1.0",
        "status": "running"
    })


class RegistrationViewSet(
    mixins.CreateModelMixin,
    GenericViewSet,
):
    serializer_class = RegistrationSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return Response(
            {"message": "Registration complete"},
            status=response.status_code)
