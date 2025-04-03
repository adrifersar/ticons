from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from apps.driver.models import Drive
from apps.trucks.models import Truck
from apps.driver.serializers import DriveSerializers
from drf_spectacular.utils import extend_schema


@extend_schema(tags=['Drivers'])
class DriveViewSets(viewsets.ModelViewSet):
    queryset = Drive.objects.all()
    serializer_class = DriveSerializers

    def get_queryset(self):
        return Drive.objects.prefetch_related('trucks')

