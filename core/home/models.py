from django.db import models
from django.contrib.auth.models import User
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json
# Create your models here.

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    notifications = models.TextField(max_length=500)
    is_seen = models.BooleanField(default=False)

    def save(self,*args, **kwargs):
        # Save first, so the unseen count includes this notification and
        # nothing is broadcast if the save fails.
        super().save(*args, **kwargs)
        channel_layer = get_channel_layer()
        notification_objs = Notification.objects.filter(user=self.user, is_seen=False)
        data = {'count': notification_objs.count(),"current_notification": self.notifications}
        async_to_sync(channel_layer.group_send)(
            "test_consumer_group",
            {
                "type": "notify",
                "message": json.dumps(data)
            }
        )
        print("Notification saved")

    def __str__(self):
        return f"Notification from {self.user.username}"

class Students(models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(max_length=100)
    address = models.CharField(max_length=100)
    age = models.IntegerField()
    
    def __str__(self):
        return self.student_name
