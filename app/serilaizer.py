from rest_framework import serializers
from .models import Student

class Stu_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'