from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from apps.driver.models import Drive
from rest_framework.decorators import action
from apps.driver.serializers import DriveSerializers
from drf_spectacular.utils import extend_schema


@extend_schema(tags=['Drivers'])
class DriveViewSets(viewsets.ModelViewSet):
    # queryset = Drive.objects.all()
    serializer_class = DriveSerializers

    def get_queryset(self):
        return Drive.objects.prefetch_related('trucks')

    @action(["POST", "GET"], detail=True, url_path='set-off-active')
    def set_off_active(self, request, pk):
        drive = self.get_object()
        drive.is_active = False
        drive.save()
        return Response({"status": f"El Chofer {drive.__str__()} esta inactivo"})

    @action(["POST", "GET"], detail=True, url_path='set-on-active')
    def set_on_active(self, request, pk):
        drive = self.get_object()
        drive.is_active = True
        drive.save()
        return Response({"status": f"El Chofer {drive.__str__()} esta activo"})
