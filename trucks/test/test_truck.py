from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import Truck
from ..factories import TruckFactory, TypeTruckFactory, TypeDischargeFactory
from ..serializers import TruckSerializers


class TypeTruckAPITests(APITestCase):

    def test_list_truck(self):
        TruckFactory.create_batch(4)
        url = reverse('truck-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_truck(self):
        type_truck = TypeTruckFactory()
        type_discharge = TypeDischargeFactory()
        data = TruckFactory.build(type_truck=type_truck, type_discharge=type_discharge)
        serializer = TruckSerializers(data)
        url = reverse('truck-list')
        response = self.client.post(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Truck.objects.count(), 1)
        truck = Truck.objects.first()
        self.assertEqual(truck.brand, data.brand)
        self.assertEqual(truck.capacity, data.capacity)
        self.assertEqual(truck.registration, data.registration)
        self.assertEqual(truck.tara, data.tara)
        self.assertEqual(truck.is_active, data.is_active)
        self.assertEqual(truck.is_propietary, data.is_propietary)
        self.assertEqual(truck.type_truck.id, data.type_truck.id)
        self.assertEqual(truck.type_discharge.id, data.type_discharge.id)

    def test_update_truck(self):
        truck = TruckFactory()
        print(truck.capacity)
        url = reverse('truck-detail', args=[truck.id])
        data = TruckFactory.build(brand='Mercedez', type_truck=truck.type_truck, type_discharge=truck.type_discharge)
        print(data.capacity)
        serializer = TruckSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        print(response.data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['brand'], 'Mercedez')

    def test_delete_truck(self):
        truck = TruckFactory()
        url = reverse('truck-detail', args=[truck.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Truck.objects.count(), 0)

    def test_get_details_truck(self):
        truck = TruckFactory()
        url = reverse('truck-detail', args=[truck.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['brand'], truck.brand)

    def test_create_truck_invalid(self):
        url = reverse('truck-list')
        data = {'brand': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
