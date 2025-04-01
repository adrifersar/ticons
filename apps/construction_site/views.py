from django.shortcuts import render
from rest_framework import viewsets
from apps.construction_site.models import ConstructionSite
from apps.construction_site.serializers import ConstructionSiteSerializers
from drf_spectacular.utils import extend_schema


@extend_schema(tags=['ConstructionSite'])
class ConstructionSiteViewSets(viewsets.ModelViewSet):
    queryset = ConstructionSite.objects.all()
    serializer_class = ConstructionSiteSerializers
