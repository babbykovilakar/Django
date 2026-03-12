from django.shortcuts import render
from django.http import HttpResponse
from .models import student

# Create your views here.
def hello_world(request):
    students = student.objects.all()
 return render(request, 'hello_world.html')