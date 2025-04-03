from rest_framework import serializers
from apps.driver.models import Drive
from apps.trucks.serializers import TruckSerializers


class DriveSerializers(serializers.ModelSerializer):
    # trucks = TruckSerializers(many=True, read_only=True)

    class Meta:
        model = Drive
        fields = '__all__'
