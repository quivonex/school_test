from django.db import models
from django.contrib.auth.hashers import make_password, check_password

from school_profile.models import schoolDetails
# from school_class_teacher.models import teacherProfile

# from school_class_teacher.models import teacherProfile

class SuperAdmin(models.Model):
    username = models.CharField(max_length=255, unique=True)  # Unique username
    full_name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)  # Email should be unique
    contact_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='superadmin_profiles/', blank=True, null=True)
    password = models.CharField(max_length=128)  # Hashed password field
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name or self.username

    def set_password(self, raw_password):
        """
        Hashes the password before saving it in the database.
        """
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """
        Compares the raw password with the hashed password.
        """
        return check_password(raw_password, self.password)


class TeacherReportingRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    teacher = models.ForeignKey('school_class_teacher.teacherProfile', on_delete=models.CASCADE, related_name='reporting_requests')
    # requested_by = models.ForeignKey(SuperAdmin, on_delete=models.SET_NULL, null=True, blank=True)
    school = models.ForeignKey(schoolDetails, on_delete=models.CASCADE, null=True, blank=True,)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    requested_at = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(SuperAdmin, on_delete=models.SET_NULL, null=True, blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'teacher_reporting_request'
        verbose_name = 'Teacher Reporting Request'
        verbose_name_plural = 'Teacher Reporting Requests'

    def __str__(self):
        return f"{self.teacher.first_name} {self.teacher.last_name} - {self.status}"


# ///////////////////////////////////////////////////////////////////////////////////////////



class school_Notice(models.Model):
    school = models.ManyToManyField(schoolDetails, related_name='school', blank=True)
    user = models.ForeignKey(SuperAdmin, on_delete=models.CASCADE,null=True)
    title = models.CharField(max_length=255)
    message = models.TextField()
    file = models.FileField(upload_to='notices/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    flag = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} - {self.message}"
    

# /////////////////////////////////////////////////////////////////////////////////////////


class Cast(models.Model):
    school = models.ForeignKey(schoolDetails, on_delete=models.CASCADE, related_name='school_cast')
    name = models.CharField(max_length=100)  # e.g., Hindu, Muslim, Christian
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    flag = models.BooleanField(default=True)


class Religion(models.Model):
    school = models.ForeignKey(schoolDetails, on_delete=models.CASCADE, related_name='school_religion')
    name = models.CharField(max_length=100)  # e.g., Hindu, Muslim, Christian
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    flag = models.BooleanField(default=True)



class Category(models.Model):
    school = models.ForeignKey(schoolDetails, on_delete=models.CASCADE, related_name='school_category')
    name = models.CharField(max_length=100)  # e.g., Hindu, Muslim, Christian
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    flag = models.BooleanField(default=True)
