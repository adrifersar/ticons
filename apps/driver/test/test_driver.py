from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from apps.driver.models import Drive
from apps.trucks.models import Truck
from apps.trucks.factories import TruckFactory
from apps.driver.factories import DriverFactory
from apps.driver.serializers import DriveSerializers


class DriverAPITests(APITestCase):

    def test_list_drive(self):
        DriverFactory.create_batch(4)
        url = reverse('drivers-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_drive(self):
        trucks_data = TruckFactory.create_batch(2)
        data = DriverFactory.build()
        serializer = DriveSerializers(data)
        serialized_data = serializer.data
        serialized_data['trucks'] = [truck.id for truck in trucks_data]

        url = reverse('drivers-list')
        response = self.client.post(url, serialized_data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Drive.objects.count(), 1)
        drive = Drive.objects.first()
        self.assertEqual(drive.name, data.name)
        self.assertEqual(drive.last_names, data.last_names)
        self.assertEqual(drive.drive_license, data.drive_license)
        self.assertEqual(drive.identity_card, data.identity_card)

        # Test the trucks relationship
        self.assertEqual(drive.trucks.count(), 2)
        for truck in trucks_data:
            self.assertIn(truck, drive.trucks.all())

    def test_update_drive(self):
        drive = DriverFactory()
        url = reverse('drivers-detail', args=[drive.id])
        truck_ids = [truck.id for truck in drive.trucks.all()]
        data = {
            'name': 'Carlos',
            'last_names': drive.last_names,
            'drive_license': '12345678901',
            'identity_card': '98765432101',
            'trucks': truck_ids,
        }

        serializer = DriveSerializers(data=data)
        serializer.is_valid(raise_exception=True)

        print(serializer.data)
        response = self.client.put(url, serializer.data, format='json')
        print(response.data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Carlos')


        # Verifica que los camiones se hayan mantenido correctamente.
        updated_drive = Drive.objects.get(id=drive.id)
        updated_truck_ids = [truck.id for truck in updated_drive.trucks.all()]
        self.assertEqual(sorted(updated_truck_ids), sorted(truck_ids))

    def test_delete_drive(self):
        drive = DriverFactory()
        url = reverse('drivers-detail', args=[drive.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Drive.objects.count(), 0)

    def test_get_details_drive(self):
        drive = DriverFactory()
        url = reverse('drivers-detail', args=[drive.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], drive.name)

    def test_create_drive_invalid(self):
        url = reverse('drivers-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
