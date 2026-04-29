from django.urls import path
from .views import FuelRouteAPIView

urlpatterns = [
    path("optimize-route/", FuelRouteAPIView.as_view(), name="optimize-route"),
]