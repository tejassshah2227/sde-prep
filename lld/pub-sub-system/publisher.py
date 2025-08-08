from message import Message

class Publisher:
    def __init__(self, topic, name):
        self.topic = topic
        self.name = name
    
    def publish(self, content, priority=1):
        """Publish a structured message to a topic."""
        message = Message(sender=self.name, content=content, priority=priority)
        print(f"Message from {self.name} to {self.topic.topic_name}: {message}")
        self.topic.publish(message)  # Call topic's publish method
