from drf_spectacular.utils import extend_schema
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from apps.trucks.models import TypeTruck, Truck, TypeDischarge
from apps.trucks.serializers import TruckSerializers, TypeTruckSerializers, TypeDischargeSerializers


# def check_truck_association(instance, truck_filter):
#     class_name_mapping = {
#         "TypeDischarge": "el tipo de descarga",
#         "TypeTruck": "el tipo de camión",
#     }
#     class_name_lower = instance.__class__.__name__
#     # Se agrega un valor por defecto en caso de que no exista en el diccionario.
#     readable_name = class_name_mapping.get(class_name_lower, class_name_lower.lower())
#     truck_exists = Truck.objects.filter(**truck_filter).exists()
#     if truck_exists:
#         return Response(
#             {"detail": f"No se puede eliminar {readable_name} porque tiene camiones asociados."},
#             status=status.HTTP_400_BAD_REQUEST,
#         )
#     return None


@extend_schema(tags=['Truck'])
class TruckViewSets(viewsets.ModelViewSet):
    queryset = Truck.objects.all()
    serializer_class = TruckSerializers


@extend_schema(tags=['Type Discharge'])
class TypeDischargeViewSets(viewsets.ModelViewSet):
    queryset = TypeDischarge.objects.all()
    serializer_class = TypeDischargeSerializers

    # def destroy(self, request, *args, **kwargs):
    #     instance = self.get_object()
    #     response = check_truck_association(instance, {"type_discharge": instance})
    #     if response:
    #         return response
    #     self.perform_destroy(instance)
    #     return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=['Type Truck'])
class TypeTruckViewSets(viewsets.ModelViewSet):
    queryset = TypeTruck.objects.all()
    serializer_class = TypeTruckSerializers

    # def destroy(self, request, *args, **kwargs):
    #     instance = self.get_object()
    #     response = check_truck_association(instance, {"type_truck": instance})
    #     if response:
    #         return response
    #     self.perform_destroy(instance)
    #     return Response(status=status.HTTP_204_NO_CONTENT)
