class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(50)

root.left = Node(20)
root.right = Node(70)

root.left.left = Node(20)
root.left.right = Node(40)

root.right.left = Node(60)
root.right.right = Node(80)

def search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    elif key > root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def print_tree(root, level=0):
    if root is None:
        print(root.right, level + 1)
        print("    " * level + str(root.data))
        print(root.left, level + 1)

insert(21,2)