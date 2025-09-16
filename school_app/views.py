from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from .models import School, Teacher, Student, Subject
from .serializers import SchoolSerializer, TeacherSerializer, StudentSerializer, SubjectSerializer
from django.db.models import Prefetch

# API Views
class SchoolListCreateAPI(generics.ListCreateAPIView):
    queryset = School.objects.all().prefetch_related('students')
    serializer_class = SchoolSerializer

class SchoolDetailAPI(generics.RetrieveAPIView):
    queryset = School.objects.all().prefetch_related('students')
    serializer_class = SchoolSerializer

class TeacherListAPI(generics.ListAPIView):
    queryset = Teacher.objects.all().prefetch_related('subjects')
    serializer_class = TeacherSerializer

# Simple UI views
def home(request):
    schools = School.objects.all().prefetch_related('students')
    return render(request, 'school_app/home.html', {'schools': schools})

def school_detail(request, pk):
    school = get_object_or_404(School.objects.prefetch_related('students'), pk=pk)
    return render(request, 'school_app/school_detail.html', {'school': school})
