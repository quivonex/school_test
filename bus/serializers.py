from rest_framework import serializers
from .models import Bus,Driver, DriverAttendance,Route,BusStop,BusLocation

class BusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bus
        fields = '__all__'  # Includes all fields from the model

class DriverSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Driver
        fields = '__all__'  # Includes all fields from the model
        

class DriverSerializer2(serializers.ModelSerializer):
    assigned_buses = BusSerializer(read_only=True,many=True)    
    class Meta:
        model = Driver
        fields = '__all__'  # Includes all fields from the model
        
class DriverAttendanceSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = DriverAttendance
        fields = '__all__'

class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = '__all__'  # Includes all fields from the model


class BusStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusStop
        fields = '__all__'  # Includes all fields from the model
        

class BusLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusLocation
        fields = '__all__'  # Includes all fields from the model
        