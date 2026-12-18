import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key):
        self.key, self.left, self.right, self.h = key, None, None, 1


h = lambda n: n.h if n else 0
bal = lambda n: h(n.left) - h(n.right)


def upd(n):
    n.h = 1 + max(h(n.left), h(n.right))


def rot_right(y):
    x = y.left
    y.left, x.right = x.right, y
    upd(y)
    upd(x)
    return x


def rot_left(x):
    y = x.right
    x.right, y.left = y.left, x
    upd(x)
    upd(y)
    return y


def balance(n):
    upd(n)
    if bal(n) > 1:
        if bal(n.left) < 0:
            n.left = rot_left(n.left)
        return rot_right(n)
    if bal(n) < -1:
        if bal(n.right) > 0:
            n.right = rot_right(n.right)
        return rot_left(n)
    return n


def insert(n, key):
    if not n:
        return Node(key)
    if key < n.key:
        n.left = insert(n.left, key)
    elif key > n.key:
        n.right = insert(n.right, key)
    return balance(n)


def delete(n, key):
    if not n:
        return None
    if key < n.key:
        n.left = delete(n.left, key)
    elif key > n.key:
        n.right = delete(n.right, key)
    elif not n.left or not n.right:
        return n.left or n.right
    else:
        m = n.right
        while m.left:
            m = m.left
        n.key = m.key
        n.right = delete(n.right, m.key)
    return balance(n)


def draw(root, title=""):
    if root is None:
        return
    g, pos = nx.DiGraph(), {}

    def walk(n, depth=0):
        if not n:
            return
        walk(n.left, depth + 1)
        pos[n.key] = (len(pos), -depth)
        walk(n.right, depth + 1)
        g.add_edges_from((n.key, c.key) for c in (n.left, n.right) if c)

    walk(root)
    g.add_nodes_from(pos)
    plt.figure()
    nx.draw(g, pos, with_labels=True, arrows=False, node_size=700, node_color="lightblue")
    plt.title(title)
    plt.show()


if __name__ == "__main__":
    root = None
    for k in [10, 20, 30, 40, 50, 25]:
        root = insert(root, k)
        draw(root, f"insert {k}")
    for k in [40, 10]:
        root = delete(root, k)
        draw(root, f"delete {k}")