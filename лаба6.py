from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# ==================== ЗАДАЧА A ====================
def is_symmetric(root):
    def mirror(left, right):
        if left is None and right is None:
            return True
        if left is None or right is None:
            return False

        return (
            left.val == right.val
            and mirror(left.left, right.right)
            and mirror(left.right, right.left)
        )

    if root is None:
        return True
    return mirror(root.left, root.right)


# ==================== ЗАДАЧА B ====================
def diameter_of_binary_tree(root):
    max_diameter = 0

    def height(node):
        nonlocal max_diameter
        if node is None:
            return 0

        left_height = height(node.left)
        right_height = height(node.right)

        max_diameter = max(max_diameter, left_height + right_height)

        return 1 + max(left_height, right_height)

    height(root)
    return max_diameter


# ==================== ЗАДАЧА C ====================
def is_cousins(root, x, y):
    info = {}

    def dfs(node, parent, depth):
        if node is None:
            return

        if node.val == x or node.val == y:
            info[node.val] = (parent, depth)

        dfs(node.left, node, depth + 1)
        dfs(node.right, node, depth + 1)

    dfs(root, None, 0)

    if x not in info or y not in info:
        return False

    parent_x, depth_x = info[x]
    parent_y, depth_y = info[y]

    return depth_x == depth_y and parent_x != parent_y


# ==================== ПРОВЕРКА РАБОТЫ ====================
if __name__ == "__main__":
    print("=== Задача A: Симметричное дерево ===")
    root_a1 = build_tree([1, 2, 2, 3, 4, 4, 3])
    print("Пример 1 [1,2,2,3,4,4,3]:", is_symmetric(root_a1))

    root_a2 = build_tree([1, 2, 2, None, 3, None, 3])
    print("Пример 2 [1,2,2,null,3,null,3]:", is_symmetric(root_a2))

    print("\n=== Задача B: Диаметр дерева ===")
    root_b1 = build_tree([1, 2, 3, 4, 5])
    print("Пример 1 [1,2,3,4,5]:", diameter_of_binary_tree(root_b1))

    root_b2 = build_tree([1, 2])
    print("Пример 2 [1,2]:", diameter_of_binary_tree(root_b2))

    print("\n=== Задача C: Кузены ===")
    root_c1 = build_tree([1, 2, 3, 4])
    print("Пример 1 [1,2,3,4], x=4, y=3:", is_cousins(root_c1, 4, 3))

    root_c2 = build_tree([1, 2, 3, None, 4, None, 5])
    print("Пример 2 [1,2,3,null,4,null,5], x=5, y=4:", is_cousins(root_c2, 5, 4))