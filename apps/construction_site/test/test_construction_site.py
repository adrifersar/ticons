from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from apps.construction_site.models import ConstructionSite
from apps.construction_site.factories import ConstructionSiteFactory
from apps.construction_site.serializers import ConstructionSiteSerializers


class ConstructionSiteAPITests(APITestCase):

    def test_construction_site_list(self):
        ConstructionSiteFactory.create_batch(4)
        url = reverse('construction-site-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 4)

    def test_create_construction_site(self):
        data = ConstructionSiteFactory.build()
        serializer = ConstructionSiteSerializers(data)
        url = reverse('construction-site-list')
        response = self.client.post(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ConstructionSite.objects.count(), 1)
        construction_site = ConstructionSite.objects.first()
        self.assertEqual(construction_site.name, data.name)
        self.assertEqual(construction_site.address, data.address)
        self.assertEqual(construction_site.code, data.code)
        self.assertEqual(construction_site.distance, data.distance)

    def test_update_construction_site(self):
        construction_site = ConstructionSiteFactory()
        url = reverse('construction-site-detail', args=[construction_site.id])
        data = ConstructionSiteFactory.build(name='Mariel')
        serializer = ConstructionSiteSerializers(data)
        response = self.client.put(url, serializer.data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Mariel')

    def test_delete_construction_site(self):
        construction_site = ConstructionSiteFactory()
        url = reverse('construction-site-detail', args=[construction_site.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(ConstructionSite.objects.count(), 0)

    def test_get_details_construction_site(self):
        construction_site = ConstructionSiteFactory()
        url = reverse('construction-site-detail', args=[construction_site.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], construction_site.name)

    def test_create_construction_site_invalid(self):
        url = reverse('construction-site-list')
        data = {'name': ''}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
