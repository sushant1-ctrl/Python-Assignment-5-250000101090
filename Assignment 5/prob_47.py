# Question 47: Write a program to create a Binary Search Tree class

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        if not self.root:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
    
    def inorder_traversal(self, node=None, first_call=True):
        if first_call:
            node = self.root
        
        if node:
            self.inorder_traversal(node.left, False)
            print(node.value, end=" ")
            self.inorder_traversal(node.right, False)

# Test BST
bst = BinarySearchTree()
values = [50, 30, 70, 20, 40, 60, 80]

for val in values:
    bst.insert(val)

print("Inorder traversal (sorted order):")
bst.inorder_traversal()
print()
