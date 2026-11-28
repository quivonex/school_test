from rest_framework import serializers
from .models import SchoolStaffProfile

class SchoolStaffProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolStaffProfile
        fields = '__all__'  # You can also list specific fields if needed
