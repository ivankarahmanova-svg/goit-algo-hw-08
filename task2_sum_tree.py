class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def sum_tree(root):
    if root is None:
        return 0
    return root.value + sum_tree(root.left) + sum_tree(root.right)
# Приклад використання
if __name__ == "__main__":
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(2)
    root.left.right = Node(7)
    print("Сума всіх значень:", sum_tree(root))  # Очікувано: 39
