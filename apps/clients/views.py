from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from apps.clients.models import Client, Bank, Currency
from apps.clients.serializers import ClientSerializers, CurrencySerializers, BankSerializers
from drf_spectacular.utils import extend_schema


def check_client_association(instance, truck_filter):
    class_name_mapping = {
        "Bank": "el banco",
        "Currency": "la moneda",
    }
    class_name_lower = instance.__class__.__name__
    # Se agrega un valor por defecto en caso de que no exista en el diccionario.
    readable_name = class_name_mapping.get(class_name_lower, class_name_lower.lower())
    clients_exists = Client.objects.filter(**truck_filter).exists()
    if clients_exists:
        return Response(
            {"detail": f"No se puede eliminar {readable_name} porque tiene clientes asociados."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    return None


@extend_schema(tags=['Clients'])
class ClientViewSets(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializers


@extend_schema(tags=['Currency'])
class CurrencyViewSet(viewsets.ModelViewSet):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializers

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        response = check_client_association(instance, {"currency": instance})
        if response:
            return response
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


@extend_schema(tags=['Bank'])
class BankViewSet(viewsets.ModelViewSet):
    queryset = Bank.objects.all()
    serializer_class = BankSerializers

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        response = check_client_association(instance, {"bank": instance})
        if response:
            return response
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)
