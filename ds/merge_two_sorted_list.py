class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
    
class Linkedlist:
    def __init__(self):
        self.head = None
    
    def insert(self, vals):
        for val in vals:
            
            new_node = Node(val)
            if not self.head:
                self.head = new_node
            else:
                curr = self.head
                while curr.next:
                    
                    curr = curr.next
                curr.next = new_node
            
    def merge_sorted(self, other):
        dummy = Node(0)
        start = dummy
        #[1,4,5] [2,3,5]
        p1, p2 = self.head, other.head
        
        while p1 and p2:
            if  p1.val < p2.val:
                start.next = p1
                p1 = p1.next
                #print(f"start1 = {start.val}")
            else:
                start.next = p2
                p2= p2.next
            
            start = start.next
            print(f"\nstart = {start.val}")
        start.next = p1 if p1 else p2
            
        
            
    def display(self):
        currentNode= self.head
        while currentNode:
            print(currentNode.val, end="->")
            currentNode = currentNode.next
        

nums1 = [1,4,5,6]
nums2 = [2,3,4]

ll1 = Linkedlist()
ll2 = Linkedlist()

ll1.insert(nums1)
ll2.insert(nums2)

print("ll1:")
ll1.display()

print("\n\nll2")
ll2.display()



ll1.merge_sorted(ll2)
print("\nAfter merge")
ll1.display()