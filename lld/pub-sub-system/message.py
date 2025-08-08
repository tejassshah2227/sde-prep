import uuid
from datetime import datetime
class Message:
    """Represents a structured message with metadata."""
    def __init__(self, sender, content, priority=1):
        self.id = str(uuid.uuid4())  # Unique message ID
        self.timestamp = datetime.utcnow()# Time of creation
        self.sender = sender  # Who sent the message
        self.content = content  # Actual message
        self.priority = priority  # Message priority (future use)

    def __str__(self):
        return f"[{self.timestamp}] {self.sender}: {self.content} (Priority: {self.priority})"

        