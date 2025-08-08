from pub_sub import Pub_Sub_System
from subscriber import Subscribers
from publisher import Publisher
from message import Message

if __name__ == "__main__":
    pub_sub = Pub_Sub_System()
    
    # Create topic
    topic1 = pub_sub.get_or_create_topic("topic1")
    topic2 = pub_sub.get_or_create_topic("topic2")
    print(topic1.topic_name)  # Output: Topic: topic1, Subscribers: []
    
    # Create subscriber
    alice = Subscribers("Alice")
    bob = Subscribers("Bob")
    
    cory = Subscribers("Cory")
    # Subscribe Alice to topic1
    
    pub_sub.subscribe(topic1.topic_name, alice)
    pub_sub.subscribe(topic1.topic_name, bob)
    
    pub_sub.subscribe(topic2.topic_name, cory)
    pub_sub.subscribe(topic2.topic_name, bob)
    
    # Print topic with updated subscribers
    print(f"Topic1: {topic1.topic_name}, subscribers: {[sub.subscriber_name for sub in topic1.subscribers]}")
    
    publisher1 = Publisher(topic1,"tech")
    publisher2 = Publisher(topic2, "geo")
    
    print(f"Topics:{pub_sub.get_topics()}")
    publisher1.publish("New AI model released!", priority=2)

    publisher2.publish("earthquake in santorini!", priority=2)
    
    