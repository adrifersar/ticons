from rest_framework import serializers
from apps.clients.models import Client, Bank, Currency


class BankSerializers(serializers.ModelSerializer):
    class Meta:
        model = Bank
        fields = '__all__'


class CurrencySerializers(serializers.ModelSerializer):
    class Meta:
        model = Currency
        fields = '__all__'


class ClientSerializers(serializers.ModelSerializer):
    bank_name = serializers.CharField(source='bank.name', read_only=True)
    currency_type = serializers.CharField(source='currency.type', read_only=True)

    class Meta:
        model = Client
        fields = ['id', 'name', 'code', 'account_number', 'phone', 'branch', 'province', 'is_active', 'bank',
                  'currency', 'bank_name', 'currency_type']
