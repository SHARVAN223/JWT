from django.shortcuts import render
from rest_framework import status, viewsets
from .models import Student
from .serilaizer import Stu_Serializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Student.objects.all()
    serializer_class = Stu_Serializer