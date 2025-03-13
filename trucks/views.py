from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from trucks.models import TypeTruck, Truck, TypeDischarge
from trucks.serializers import TruckSerializers, TypeTruckSerializers, TypeDischargeSerializers


class TruckViewSets(viewsets.ModelViewSet):
    queryset = Truck.objects.all()
    serializer_class = TruckSerializers


class TypeDischargeViewSets(viewsets.ModelViewSet):
    queryset = TypeDischarge.objects.all()
    serializer_class = TypeDischargeSerializers

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        # Verifica si hay camiones asociados a un tipo de descarga
        truck_exists = Truck.objects.filter(type_discharge=instance).exists()

        if truck_exists:
            return Response(
                {"detail": "No se puede eliminar el tipo de descarga porque tiene camiones asociados."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Si no hay tipos de descarga, permite la eliminación
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class TypeTruckViewSets(viewsets.ModelViewSet):
    queryset = TypeTruck.objects.all()
    serializer_class = TypeTruckSerializers

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        # Verifica si hay camiones asociados a un tipo de descarga
        truck_exists = Truck.objects.filter(type_truck=instance).exists()

        if truck_exists:
            return Response(
                {"detail": "No se puede eliminar el tipo de camión porque tiene camiones asociados."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Si no hay tipos de camiones asociados, permite la eliminación
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)
