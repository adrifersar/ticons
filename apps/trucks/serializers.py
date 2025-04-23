from rest_framework import serializers


from apps.trucks.models import TypeTruck, TypeDischarge, Truck


class TypeTruckSerializers(serializers.ModelSerializer):
    class Meta:
        model = TypeTruck
        fields = '__all__'


class TypeDischargeSerializers(serializers.ModelSerializer):
    class Meta:
        model = TypeDischarge
        fields = '__all__'


class TruckSerializers(serializers.ModelSerializer):
    truck_name = serializers.CharField(source='type_truck.name', read_only=True)
    discharge_name = serializers.CharField(source='type_discharge.name', read_only=True)
    # drivers = DriveSerializers(many=True, read_only=True)

    class Meta:
        model = Truck
        fields = ['id', 'brand', 'capacity', 'registration', 'tara', 'is_active', 'is_proprietary', 'type_truck',
                  'type_discharge', 'truck_name', 'discharge_name']
