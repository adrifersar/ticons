from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import Bank
from ..factories import BankFactory
from ..serializers import BankSerializers


class BankAPITests(APITestCase):

    def test_list_bank(self):
        BankFactory.create_batch(4)
        url = reverse('bank-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_bank(self):
        data = BankFactory.build()
        serializer = BankSerializers(data)
        url = reverse('bank-list')
        response = self.client.post(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Bank.objects.count(), 1)
        bank = Bank.objects.first()
        self.assertEqual(bank.name, data.name)

    def test_update_bank(self):
        bank = BankFactory()
        url = reverse('bank-detail', args=[bank.id])
        data = BankFactory.build()
        serializer = BankSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Bank.objects.get(id=bank.id).name, data.name)

    def test_delete_bank(self):
        bank = BankFactory()
        url = reverse('bank-detail', args=[bank.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Bank.objects.count(), 0)

    def test_get_details_bank(self):
        bank = BankFactory()
        url = reverse('bank-detail', args=[bank.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], bank.name)

    def test_create_bank_invalid(self):
        url = reverse('bank-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
