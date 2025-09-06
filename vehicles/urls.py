from django.urls import path, include
from rest_framework.routers import DefaultRouter
from vehicles.views import VehicleTypeViewSet, VehicleViewSet

router = DefaultRouter()
router.register('vehicles/type', VehicleTypeViewSet)
router.register('vehicles', VehicleViewSet)

urlpatters = [
    path('', include(router.urls)),
]