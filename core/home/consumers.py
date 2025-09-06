from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from channels.generic.websocket import AsyncWebsocketConsumer
class TestConsumer(WebsocketConsumer):
    def connect(self):
        self.room_name ="test_consumer"
        self.room_name_group ="test_consumer_group"
        # Join student data group for real-time updates
        self.student_data_group = "student_data_group"
        async_to_sync(self.channel_layer.group_add)(self.room_name_group, self.channel_name)
        async_to_sync(self.channel_layer.group_add)(self.student_data_group, self.channel_name)
        self.accept()
        self.send(text_data=json.dumps({'status': '200'}))

    def disconnect(self, close_code):
        async_to_sync(self.channel_layer.group_discard)(self.room_name_group, self.channel_name)
        async_to_sync(self.channel_layer.group_discard)(self.student_data_group, self.channel_name)

    def receive(self, text_data):
        self.send(text_data="Hello, WebSocket!")

    def notify(self, event):
            message = event["message"]
            self.send(text_data=message)    

    def send_student_data(self, event):
        """Handle student data from thread and send to frontend"""
        message = event["message"]
        self.send(text_data=json.dumps({
            'type': 'student_data',
            'data': json.loads(message)
        }))
    
    def send_notification(self, event):
        print("Notification event received in consumer")
        data = json.loads(event['message'])
        self.send(text_data=json.dumps({'payload': data}))
        print("Notification sent to WebSocket client")

class NewConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = "test_consumer"
        self.room_group_name = "test_consumer_group"

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()
        await self.send(text_data=json.dumps({'status': '200'}))

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        await self.send(text_data="Hello, WebSocket!")

    async def notify(self, event):
        message = event["message"]
        await self.send(text_data=message)

    async def send_notification(self, event):
        print("Notification event received in consumer")
        data = json.loads(event['message'])
        await self.send(text_data=json.dumps({'payload': data}))
        print("Notification sent to WebSocket client")