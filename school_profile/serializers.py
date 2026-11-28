from urllib import response
from django.forms import ValidationError
from rest_framework import serializers

from school_class_teacher.models import teacherProfile
from student_profile.models import StudentProfile
from  school_profile.filters import apply_filters
from .models import AdminProfile, schoolDetails,Notice
from django.contrib.auth.hashers import make_password, check_password

# class schoolDetailsSerializer(serializers.ModelSerializer):
#     school_logo_url = serializers.SerializerMethodField()
#     grant_certificate_url = serializers.SerializerMethodField()

#     class Meta:
#         model = schoolDetails
#         fields = "__all__"  # Or explicitly list them
#         # Optionally add: extra_fields = ['school_logo_url', 'grant_certificate_url']

#     def get_school_logo_url(self, obj):
#         # if obj.school_logo:
#         if obj.school_logo and hasattr(obj.school_logo, 'url'):
#             return self.context["request"].build_absolute_uri(obj.school_logo.url)
#         return None

#     def get_grant_certificate_url(self, obj):
#         if obj.grant_certificate:
#             return self.context["request"].build_absolute_uri(obj.grant_certificate.url)
#         return None

from rest_framework import serializers
from .models import schoolDetails

class schoolDetailsSerializer(serializers.ModelSerializer):
    school_logo_url = serializers.SerializerMethodField()
    grant_certificate_url = serializers.SerializerMethodField()

    class Meta:
        model = schoolDetails
        fields = '__all__'  # Includes all model fields
        # These custom URL fields will be added automatically

    def get_school_logo_url(self, obj):
        request = self.context.get('request')
        if obj.school_logo and hasattr(obj.school_logo, 'url') and request:
            return request.build_absolute_uri(obj.school_logo.url)
        return None

    def get_grant_certificate_url(self, obj):
        request = self.context.get('request')
        if obj.grant_certificate and hasattr(obj.grant_certificate, 'url') and request:
            return request.build_absolute_uri(obj.grant_certificate.url)
        return None


class AdminProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdminProfile
        fields = ['id','school', 'first_name', 'last_name', 'username', 'email', 'password']

class NoticeSerializer(serializers.ModelSerializer):
    students = serializers.PrimaryKeyRelatedField(
        queryset=StudentProfile.objects.all(), many=True, required=False
    )
    teachers = serializers.PrimaryKeyRelatedField(
        queryset=teacherProfile.objects.all(), many=True, required=False
    )

    class Meta:
        model = Notice
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at']


from rest_framework import serializers
from .models import RoleTabAccess

class RoleTabAccessSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoleTabAccess
        fields = ['id', 'role', 'allowed_tabs']
# serializers.py
from rest_framework import serializers
from .models import Trust

class TrustSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trust
        fields = '__all__'


# /////////////////////////////////////////////////////////


from rest_framework import serializers
from .models import Visitor
from rest_framework.views import APIView

class VisitorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Visitor
        fields = '__all__'


# /////////////////////////////////////////////////////////////

from rest_framework import serializers
from .models import DonationRegister

class DonationRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonationRegister
        fields = '__all__'


# ////////////////////////////////////////////////////////////

from rest_framework import serializers
from .models import StaffTour

class StaffTourSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffTour
        fields = '__all__'

# ////////////////////////////////////////////////////////////////////


from rest_framework import serializers
from .models import TimeMaster, BreakTime, Period


class BreakTimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BreakTime
        fields = '__all__'


class PeriodSerializer(serializers.ModelSerializer):
    class Meta:
        model = Period
        fields = '__all__'


# class TimeMasterSerializer(serializers.ModelSerializer):
#     weekday_display = serializers.CharField(source='get_weekday_display', read_only=True)
#     breaks = BreakTimeSerializer(many=True, read_only=True)
   
#     class Meta:
#         model = TimeMaster
#         fields = '__all__'


class TimeMasterSerializer(serializers.ModelSerializer):
    weekday_display = serializers.CharField(source='get_weekday_display', read_only=True)
    break_time = BreakTimeSerializer(many=True, read_only=True)
    
    class Meta:
        model = TimeMaster
        fields = '__all__'

    def validate_periods(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError("Periods must be a list.")
        for period in value:
            if not all(k in period for k in ['period_number', 'start_time', 'end_time']):
                raise serializers.ValidationError("Each period must include 'period_number', 'start_time', and 'end_time'.")
        return value


from rest_framework import serializers
from .models import LeavePolicy

class LeavePolicySerializer(serializers.ModelSerializer):
    class Meta:
        model = LeavePolicy
        fields =  '__all__'
