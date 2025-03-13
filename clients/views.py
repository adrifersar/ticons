from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from clients.models import Client, Bank, Currency
from clients.serializers import ClientSerializers, CurrencySerializers, BankSerializers
from django.shortcuts import get_object_or_404


class ClientViewSets(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializers


class CurrencyViewSet(viewsets.ModelViewSet):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializers

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        # Verifica si hay clientes asociados a una moneda
        client_exists = Client.objects.filter(currency=instance).exists()

        if client_exists:
            return Response(
                {"detail": "No se puede eliminar la moneda porque tiene clientes asociados."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Si no hay clientes asociados, permite la eliminación
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class BankViewSet(viewsets.ModelViewSet):
    queryset = Bank.objects.all()
    serializer_class = BankSerializers


    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        # Verifica si hay clientes asociados al banco
        client_exists = Client.objects.filter(bank=instance).exists()

        if client_exists:
            return Response(
                {"detail": "No se puede eliminar el banco porque tiene clientes asociados."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Si no hay clientes asociados, permite la eliminación
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)