from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import TypeTruck
from ..factories import TypeTruckFactory
from ..serializers import TypeTruckSerializers


class TypeTruckAPITests(APITestCase):

    def test_list_type_truck(self):
        TypeTruckFactory.create_batch(4)
        url = reverse('type-truck-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_type_truck(self):
        # Genere los datos de prueba
        data = TypeTruckFactory.build()
        serializer = TypeTruckSerializers(data)

        # Envía una petición POST a la API para crear el Tipo de Camión
        url = reverse('type-truck-list')
        response = self.client.post(url, serializer.data, format='json')

        # Verifica que la respuesta sea exitosa
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Verifica que el tipo de camión se haya creado en la base de datos
        self.assertEqual(TypeTruck.objects.count(), 1)

        # Verifica que los datos del tipo de camión creado coincidan con los datos enviados
        type_truck = TypeTruck.objects.first()
        self.assertEqual(type_truck.name, data.name)

    def test_update_type_truck(self):
        type_truck = TypeTruckFactory()
        url = reverse('type-truck-detail', args=[type_truck.id])
        data = TypeTruckFactory.build()
        serializer = TypeTruckSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(TypeTruck.objects.get(id=type_truck.id).name, data.name)

    def test_delete_type_truck(self):
        type_truck = TypeTruckFactory()
        url = reverse('type-truck-detail', args=[type_truck.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(TypeTruck.objects.count(), 0)

    def test_get_details_type_truck(self):
        type_truck = TypeTruckFactory()
        url = reverse('type-truck-detail', args=[type_truck.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], type_truck.name)

    def test_create_type_truck_invalid(self):
        url = reverse('type-truck-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


