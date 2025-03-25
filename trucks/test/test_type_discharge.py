from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from ..models import TypeDischarge
from ..factories import TypeDischargeFactory
from ..serializers import TypeDischargeSerializers


class TypeDischargeAPITests(APITestCase):

    def test_list_type_discharge(self):
        TypeDischargeFactory.create_batch(4)
        url = reverse('type-discharge-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_type_discharge(self):
        # Genere los datos de prueba
        data = TypeDischargeFactory.build()
        serializer = TypeDischargeSerializers(data)

        # Envía una petición POST a la API para crear el Tipo de Descarga
        url = reverse('type-discharge-list')
        response = self.client.post(url, serializer.data, format='json')

        # Verifica que la respuesta sea exitosa
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Verifica que el tipo de descarga se haya creado en la base de datos
        self.assertEqual(TypeDischarge.objects.count(), 1)

        # Verifica que los datos del tipo de descarga creado coincidan con los datos enviados
        type_truck = TypeDischarge.objects.first()
        self.assertEqual(type_truck.name, data.name)

    def test_update_type_discharge(self):
        type_discharge = TypeDischargeFactory()
        url = reverse('type-discharge-detail', args=[type_discharge.id])
        data = TypeDischargeFactory.build()
        serializer = TypeDischargeSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(TypeDischarge.objects.get(id=type_discharge.id).name, data.name)

    def test_delete_type_discharge(self):
        type_discharge = TypeDischargeFactory()
        url = reverse('type-discharge-detail', args=[type_discharge.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(TypeDischarge.objects.count(), 0)

    def test_get_details_type_discharge(self):
        type_discharge = TypeDischargeFactory()
        url = reverse('type-discharge-detail', args=[type_discharge.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], type_discharge.name)

    def test_create_type_discharge_invalid(self):
        url = reverse('type-discharge-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
