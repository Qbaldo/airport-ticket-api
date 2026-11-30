from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def api_root(request):
    return Response({
        "message": "Airport Ticket API",
        "version": "0.1.0",
        "status": "running"
    })
