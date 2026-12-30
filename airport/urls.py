from rest_framework.routers import DefaultRouter

from airport.views import (
    AirportViewSet,
    AirplaneTypeViewSet,
    AirplaneViewSet,
    RouteViewSet,
    CrewViewSet,
    OrderViewSet,
    TicketViewSet,
    FlightViewSet,
)
from config.views import RegistrationViewSet

router = DefaultRouter()

router.register("airport", AirportViewSet)
router.register("airplane_type", AirplaneTypeViewSet)
router.register("airplane", AirplaneViewSet)
router.register("route", RouteViewSet)
router.register("crew", CrewViewSet)
router.register("order", OrderViewSet)
router.register("ticket", TicketViewSet)
router.register("flight", FlightViewSet)
router.register("register", RegistrationViewSet, basename="register")

urlpatterns = router.urls
