from django.shortcuts import render
from .thread import *
from .models import *
from faker import Faker
fake = Faker()
import threading
import time
from django.http import JsonResponse
# Create your views here.

def home(request):
    return render(request, 'index.html')

def generate_student_data(request):
    total = int(request.GET.get('total', 10))
    CreateStudentThread(total).start()
    return JsonResponse({"status": "Thread started", "total": total})