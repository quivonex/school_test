from rest_framework import serializers

# from school_attendance.bus.serializers import BusSerializer
from school_profile.models import schoolDetails
from school_class_teacher.serializers import TeacherProfileSerializernew
from .models import SuperAdmin,TeacherReportingRequest, school_Notice

# class SuperAdminSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = SuperAdmin
#         fields = ['id', 'username', 'full_name', 'email', 'contact_number', 'address', 'profile_image', 'is_active', 'created_at', 'updated_at']

from rest_framework import serializers
from .models import SuperAdmin
from django.contrib.auth.hashers import make_password

class SuperAdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)  # Add this

    class Meta:
        model = SuperAdmin
        fields = ['id', 'username', 'full_name', 'email', 'contact_number', 'address',
                  'profile_image', 'password', 'is_active', 'created_at', 'updated_at']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

    def update(self, instance, validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data['password'])
        return super().update(instance, validated_data)


# class TeacherReportingRequestSerializer(serializers.ModelSerializer):
#     teacher_name = serializers.SerializerMethodField()
#     reviewed_by_name = serializers.SerializerMethodField()

#     class Meta:
#         model = TeacherReportingRequest
#         fields = [
#             'id',
#             'teacher',
#             'school',
#             'teacher_name',
#             'status',
#             'requested_at',
#             'reviewed_by',
#             'reviewed_by_name',
#             'reviewed_at',
#             'remarks',
#         ]


from rest_framework import serializers
from .models import TeacherReportingRequest
from rest_framework.relations import StringRelatedField

class TeacherReportingRequestSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = TeacherReportingRequest
        fields = '__all__'



class TeacherReportingRequestSerializer2(serializers.ModelSerializer):
    # teacher=stringRelatedField(read_only=True)  
    teacher = serializers.StringRelatedField()

    class Meta:
        model = TeacherReportingRequest
        fields = '__all__'




# from .models import schoolDetails
class schoolNoticeSerializer(serializers.ModelSerializer):
    school = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=schoolDetails.objects.all()
    )

    class Meta:
        model = school_Notice
        fields = '__all__'

    # def create(self, validated_data):
    #     school_data = validated_data.pop('school', [])
    #     notice = school_Notice.objects.create(**validated_data)
    #     notice.school.set(school_data)
    #     return notice
from rest_framework import serializers
from .models import Cast, Religion, Category


class CastSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cast
        fields = '__all__'


class ReligionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Religion
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
