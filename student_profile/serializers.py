from rest_framework import serializers
from bus.serializers import BusSerializer
from .models import StudentProfile,BonafideEntry,FormerStudentBonafide


from rest_framework import serializers
from .models import StudentProfile
from rest_framework import serializers
from .models import StudentProfile

class StudentProfileSerializerU(serializers.ModelSerializer):
    standard = serializers.CharField(source="classroom.standard", read_only=True)
    division = serializers.CharField(source="classroom.division", read_only=True)
    
    student_photo = serializers.ImageField(use_url=True, required=False, allow_null=True)
    birth_certificate = serializers.FileField(use_url=True, required=False, allow_null=True)
    medical_certificate = serializers.FileField(use_url=True, required=False, allow_null=True)
    qr_code = serializers.ImageField(use_url=True, required=False, allow_null=True)

    roll_number_type = serializers.CharField(
        required=False, allow_blank=True,
        help_text="Choose roll number type: 'surname', 'mother_first_name', or 'student_first_name'"
    )
    roll_number = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = StudentProfile
        fields = '__all__'


class StudentProfileSerializer(serializers.ModelSerializer):
    standard = serializers.CharField(source="classroom.standard", read_only=True)
    division = serializers.CharField(source="classroom.division", read_only=True)
    student_photo = serializers.ImageField(use_url=True, required=False, allow_null=True)
    birth_certificate = serializers.FileField(use_url=True, required=False, allow_null=True)
    medical_certificate = serializers.FileField(use_url=True, required=False, allow_null=True)
    qr_code = serializers.ImageField(use_url=True, required=False, allow_null=True)

    roll_number_type = serializers.CharField(
        required=False, allow_blank=True,
        help_text="Choose roll number type: 'surname', 'mother_first_name', or 'student_first_name'"
    )
    roll_number = serializers.CharField(required=False, allow_blank=True,)
    class Meta:
        model = StudentProfile
        fields = '__all__'



class StudentProfileSerializer2(serializers.ModelSerializer):
    standard = serializers.CharField(source="classroom.standard", read_only=True)
    division = serializers.CharField(source="classroom.division", read_only=True)
    bus=BusSerializer(read_only=True)
    
    roll_number_type = serializers.CharField(
        required=False, allow_blank=True,
        help_text="Choose roll number type: 'surname', 'mother_first_name', or 'student_first_name'"
    )
    roll_number = serializers.CharField(required=False, allow_blank=True,)
    class Meta:
        model = StudentProfile
        fields = '__all__'


class BonafiedSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = BonafideEntry
        fields = '__all__'




class FormerStudentBonafideSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = FormerStudentBonafide
        fields = '__all__'


from rest_framework import serializers
from .models import FoodLog

class FoodLogSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = FoodLog
        fields = '__all__'
  
