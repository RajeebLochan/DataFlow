from django.shortcuts import render
from .thread import *
from .models import *
from faker import Faker
fake = Faker()
import threading
import time
from django.http import JsonResponse
# Create your views here.

# Upper limit so one request can't start an endless background job.
MAX_STUDENTS_PER_REQUEST = 100  # matches the max on the form

def home(request):
    return render(request, 'index.html')

def generate_student_data(request):
    try:
        total = int(request.GET.get('total', 10))
    except (TypeError, ValueError):
        return JsonResponse({"error": "total must be a whole number"}, status=400)
    if not 1 <= total <= MAX_STUDENTS_PER_REQUEST:
        return JsonResponse(
            {"error": f"total must be between 1 and {MAX_STUDENTS_PER_REQUEST}"},
            status=400,
        )
    CreateStudentThread(total).start()
    return JsonResponse({"status": "Thread started", "total": total})