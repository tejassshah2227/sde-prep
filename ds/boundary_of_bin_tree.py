class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def boundaryOfBinaryTree(root: TreeNode):
    if not root:
        return []

    # Helper function to get the left boundary
    def get_left_boundary(node):
        boundary = []
        while node:
            if node.left or node.right:  # Skip leaf nodes
                boundary.append(node.val)
                print(f"get_left_boundary: {boundary}")
            if node.left:
                node = node.left
            else:
                node = node.right
        return boundary

    # Helper function to get the right boundary (reverse order)
    def get_right_boundary(node):
        boundary = []
        while node:
            if node.left or node.right:  # Skip leaf nodes
                boundary.append(node.val)
                print(f"get_right_boundary: {boundary}")
            if node.right:
                node = node.right
            else:
                node = node.left
        return boundary[::-1]  # Reverse the right boundary

    # Helper function to get the leaves
    def get_leaves(node):
        leaves = []
        if not node:
            return leaves
        if not node.left and not node.right:
            leaves.append(node.val)
            print(f"get_leaves: {leaves}")
        leaves.extend(get_leaves(node.left))
        leaves.extend(get_leaves(node.right))
        return leaves

    # Get the left boundary, leaves, and right boundary
    left_boundary = get_left_boundary(root.left)
    leaves = get_leaves(root)
    right_boundary = get_right_boundary(root.right)
    print(f"[{left_boundary}], [{leaves}],[{right_boundary}]")

    # Combine the results, ensuring the root node is only included once
    return [root.val] + left_boundary + leaves + right_boundary

# Example usage:
# Construct the tree: [1, null, 2, 3, 4]
root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)
root.right.right = TreeNode(4)

print(boundaryOfBinaryTree(root))  # Expected Output: [1, 3, 4, 2]
