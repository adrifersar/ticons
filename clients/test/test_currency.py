from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import Currency
from ..factories import CurrencyFactory
from ..serializers import CurrencySerializers


class CurrencyAPITests(APITestCase):

    def test_list_currency(self):
        CurrencyFactory.create_batch(4)
        url = reverse('currency-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_currency(self):
        data = CurrencyFactory.build()
        serializer = CurrencySerializers(data)
        url = reverse('currency-list')
        response = self.client.post(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Currency.objects.count(), 1)
        currency = Currency.objects.first()
        self.assertEqual(currency.type, data.type)

    def test_update_currency(self):
        currency = CurrencyFactory()
        url = reverse('currency-detail', args=[currency.id])
        data = CurrencyFactory.build()
        serializer = CurrencySerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Currency.objects.get(id=currency.id).type, data.type)

    def test_delete_currency(self):
        currency = CurrencyFactory()
        url = reverse('currency-detail', args=[currency.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Currency.objects.count(), 0)

    def test_get_details_currency(self):
        currency = CurrencyFactory()
        url = reverse('currency-detail', args=[currency.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['type'], currency.type)

    def test_create_currency_invalid(self):
        url = reverse('currency-list')
        data = {'type': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
