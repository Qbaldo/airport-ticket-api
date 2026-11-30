from rest_framework.routers import DefaultRouter

from airport.views import AirportViewSet

router = DefaultRouter()

router.register('airport', AirportViewSet)

urlpatterns = router.urls
