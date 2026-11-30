from django.contrib import admin
from django.urls import include, path

from config.views import api_root


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api_root, name="api-root"),
    path("api/", include("airport.urls")),
]
