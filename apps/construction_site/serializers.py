from rest_framework import serializers
from apps.construction_site.models import ConstructionSite


class ConstructionSiteSerializers(serializers.ModelSerializer):
    class Meta:
        model = ConstructionSite
        fields = '__all__'
