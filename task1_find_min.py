class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def find_min(root):
    current = root
    while current.left is not None:
        current = current.left
    return current.value if current else None
# Приклад використання
if __name__ == "__main__":
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(2)
    root.left.right = Node(7)
    print("Найменше значення:", find_min(root))  # Очікувано: 2