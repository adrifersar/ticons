from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import Client
from ..factories import CurrencyFactory, BankFactory, ClientFactory
from ..serializers import ClientSerializers


class ClientAPITests(APITestCase):

    def test_list_client(self):
        ClientFactory.create_batch(4)
        url = reverse('clients-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_client(self):
        bank = BankFactory()
        currency = CurrencyFactory()
        data = ClientFactory.build(bank=bank, currency=currency)
        serializer = ClientSerializers(data)
        url = reverse('clients-list')
        response = self.client.post(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Client.objects.count(), 1)
        client = Client.objects.first()
        self.assertEqual(client.name, data.name)
        self.assertEqual(client.code, data.code)
        self.assertEqual(client.account_number, data.account_number)
        self.assertEqual(client.phone, data.phone)
        self.assertEqual(client.branch, data.branch)
        self.assertEqual(client.province, data.province)
        self.assertEqual(client.is_active, data.is_active)
        self.assertEqual(client.bank.id, data.bank.id)
        self.assertEqual(client.currency.id, data.currency.id)
        print(response.data)

    def test_update_client(self):
        client = ClientFactory()
        url = reverse('clients-detail', args=[client.id])
        data = ClientFactory.build(name='Carlos', bank=client.bank, currency=client.currency)
        serializer = ClientSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Carlos')
        print(response.data)

    def test_delete_client(self):
        client = ClientFactory()
        url = reverse('clients-detail', args=[client.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Client.objects.count(), 0)

    def test_get_details_client(self):
        client = ClientFactory()
        url = reverse('clients-detail', args=[client.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], client.name)

    def test_create_client_invalid(self):
        url = reverse('clients-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        print(response.data)
