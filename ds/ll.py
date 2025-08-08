class Node:
    def __init__(self, val):
      self.val = val
      self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insertAtEnd(self, data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            return
        currentNode = self.head
        while currentNode.next:
            currentNode = currentNode.next
        currentNode.next = newNode

    def insertAtBeg(self, data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode
        
    def display(self):
        currentNode= self.head
        while currentNode:
            print(currentNode.val, end="->")
            currentNode = currentNode.next
    
    def deleteNode(self, val):
        current = self.head
        previous = None
        
        while current:
            print(f"\n{current.val}")
            if current.val == val:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return
            previous = current
            current = current.next
            print(f"prev:{previous.val} ,curr:{current.val}")
            
ll = LinkedList()
ll.insertAtEnd(5)
ll.insertAtEnd(3)
ll.insertAtEnd(1)
ll.insertAtBeg(4)
print("before delete")
ll.display()
ll.deleteNode(3)
print("\nafter delete")
ll.display()
