from message import Message
class Subscribers:
    def __init__(self, subscriber_name):
        self.subscriber_name = subscriber_name
    
    def receive_message(self, topic: str, msg: Message):
        print(f"{self.subscriber_name} received on {topic}: {msg}")
