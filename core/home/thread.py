import threading
from .models import *
from faker import Faker
fake = Faker()
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json

import time
import random

class CreateStudentThread(threading.Thread):
    
    def __init__(self , total):
        self.total = total
        threading.Thread.__init__(self)
    
    def run(self):
        try:
            channel_layer = get_channel_layer()
            for i in range(self.total):
                # Create fake student data
                student_data = {
                    'name': fake.name(),
                    'email': fake.email(),
                    'address': fake.address(),
                    'age': fake.random_int(min=18, max=25),
                    'progress': i + 1,
                    'total': self.total
                }
                
                # Save to database
                Students.objects.create(
                    student_name=student_data['name'],
                    student_email=student_data['email'],
                    address=student_data['address'],
                    age=student_data['age']
                )
                
                # Send to WebSocket
                async_to_sync(channel_layer.group_send)(
                    "student_data_group",
                    {
                        "type": "send_student_data",
                        "message": json.dumps(student_data)
                    }
                )
                
                print(f'Created student {i+1}: {student_data["name"]}')
                time.sleep(1)
                
        except Exception as e:
            print(e)
            
            
class AnotherThread(threading.Thread):
    
    def __init__(self , total):
        self.total = total
        threading.Thread.__init__(self)
    
    def run(self):
        try:
            for i in range(self.total):
                print(f'We are inside second thread {i}')
                time.sleep(1)

        except Exception as e:
            print(e)
        
        
    