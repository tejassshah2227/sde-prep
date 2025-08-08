
import threading
from subscriber import Subscribers
class Topic:
    def __init__(self, topic_name):
        self.topic_name = topic_name
        self.subscribers = []
        self.lock = threading.Lock()
    
    def add_subscriber(self, subscriber: Subscribers):
        with self.lock:
            if subscriber not in self.subscribers:
                self.subscribers.append(subscriber)
                print(f"Subscriber: {subscriber.subscriber_name} added to topic: {self.topic_name}")
    
    def publish(self, message):
        """Send message to all subscribers."""
        with self.lock:
            for subscriber in self.subscribers:
                subscriber.receive_message(self.topic_name, message)