class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = None
        self.right = None
    
class BST:
    def __init__(self, root):
        self.root = TreeNode(root)
    
    def insert(self, value):
        curr = self.root
        print(f"curr={curr}, val={value}")
        while True:
            if value > curr.value:
                if curr.right is None:
                    print("in right")
                    curr.right = TreeNode(value)
                    break
                curr = curr.right
            elif value < curr.value:
                if curr.left is None:
                    print("in left")
                    curr.left = TreeNode(value)
                    break
                curr = curr.left
            else:
                print("val already exist")
                break
    
    def print_tree(self):
        print("Printing inorder")
        self.inorder_traversal(self.root)
    
    def inorder_traversal(self, root):
        if root is not None:
            self.inorder_traversal(root.left)
            print(f"{root.value}", end="->")
            self.inorder_traversal(root.right)
    
    def delete(self, node, value):
        if not node:
            print(f"{value} not found in Tree")
            return node

        if value < node.value:
            node.left = self.delete(node.left, value)
        elif value > node.value:
            node.right = self.delete(node.right, value)
        # leaf node
        else:
            if not node.left and not node.right:
                return None
            
            #one child
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            # Case 3: Two children
            # Find inorder successor (min value in right subtree)
            successor = self.get_min(node.right)
            node.value = successor.value  # Copy successor's value
            node.right = self.delete(node.right, successor.value)  #
        
            
            
            
bst = BST(10)
bst.insert(5)
bst.insert(15)
bst.print_tree()
print("\n")
bst.insert(2)
bst.insert(22)
bst.insert(26)
bst.insert(21)
bst.print_tree()
print("\n")
print("delete")
bst.delete(bst.root, 5)
bst.print_tree()

