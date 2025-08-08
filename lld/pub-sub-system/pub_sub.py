import threading
from topic import Topic
class Pub_Sub_System:
    def __init__(self):
        self.topics = {} #{topicname: Topic Instance}
        self.lock = threading.Lock()
    
    def get_topics(self):
        return self.topics
    
    def get_or_create_topic(self,topic_name):
        with self.lock:
            if topic_name not in self.topics:
                self.topics[topic_name] = Topic(topic_name)
            return self.topics[topic_name]
    
    def subscribe(self , topic_name, subscriber):
        topic = self.topics.get(topic_name)
        if topic:
            subscriber = topic.add_subscriber(subscriber)