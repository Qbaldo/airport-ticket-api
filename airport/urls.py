from rest_framework.routers import DefaultRouter

from airport.views import (AirportViewSet,
                           AirplaneTypeViewSet)

router = DefaultRouter()

router.register("airport", AirportViewSet)
router.register("airplane_type", AirplaneTypeViewSet)

urlpatterns = router.urls
