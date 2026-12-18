class BinaryHeap:
    def __init__(self, values=()):
        self.a = list(values)
        for i in range(len(self.a) // 2 - 1, -1, -1):
            self._down(i)

    def _down(self, i):
        n = len(self.a)
        while 2 * i + 1 < n:
            j = 2 * i + 1
            if j + 1 < n and self.a[j + 1] < self.a[j]:
                j += 1
            if self.a[i] <= self.a[j]:
                break
            self.a[i], self.a[j] = self.a[j], self.a[i]
            i = j

    def _up(self, i):
        while i and self.a[i] < self.a[(i - 1) // 2]:
            p = (i - 1) // 2
            self.a[i], self.a[p] = self.a[p], self.a[i]
            i = p

    def add(self, x):
        self.a.append(x)
        self._up(len(self.a) - 1)

    def _remove(self, i):
        x = self.a[i]
        y = self.a.pop()
        if i < len(self.a):
            self.a[i] = y
            self._up(i)
            self._down(i)
        return x

    def find_min(self):
        return self.a[0]

    def find_max(self):
        return max(self.a)

    def delete_min(self):
        return self._remove(0)

    def delete_max(self):
        return self._remove(self.a.index(max(self.a)))

    @classmethod
    def merge(cls, *heaps):
        return cls(x for h in heaps for x in h.a)


class Node:
    def __init__(self, x):
        self.x = x
        self.left = self.right = None
        self.rank = 1


class LeftistHeap:
    def __init__(self, values=()):
        self.root = None
        for x in values:
            self.add(x)

    @staticmethod
    def _rank(n):
        return n.rank if n else 0

    @classmethod
    def _merge(cls, a, b):
        if not a:
            return b
        if not b:
            return a
        if a.x > b.x:
            a, b = b, a
        a.right = cls._merge(a.right, b)
        if cls._rank(a.left) < cls._rank(a.right):
            a.left, a.right = a.right, a.left
        a.rank = cls._rank(a.right) + 1
        return a

    def add(self, x):
        self.root = self._merge(self.root, Node(x))

    @classmethod
    def _values(cls, n):
        if n:
            yield n.x
            yield from cls._values(n.left)
            yield from cls._values(n.right)

    def find_min(self):
        return self.root.x

    def find_max(self):
        return max(self._values(self.root))

    def _remove(self, n, x):
        if not n:
            return None, False
        if n.x == x:
            return self._merge(n.left, n.right), True
        n.left, found = self._remove(n.left, x)
        if not found:
            n.right, found = self._remove(n.right, x)
        if found:
            if self._rank(n.left) < self._rank(n.right):
                n.left, n.right = n.right, n.left
            n.rank = self._rank(n.right) + 1
        return n, found

    def delete_min(self):
        x = self.find_min()
        self.root = self._merge(self.root.left, self.root.right)
        return x

    def delete_max(self):
        x = self.find_max()
        self.root, _ = self._remove(self.root, x)
        return x

    @classmethod
    def merge(cls, *heaps):
        result = cls()
        for h in heaps:
            result.root = cls._merge(result.root, h.root)
            h.root = None
        return result


if __name__ == "__main__":
    b1 = BinaryHeap([7, 2, 9])
    b2 = BinaryHeap([4, 1, 6])

    print("ДВОИЧНАЯ КУЧА")
    print("Исходная куча:", b1.a)
    print("Минимум:", b1.find_min())
    print("Максимум:", b1.find_max())
    print("Удаление минимума:", b1.delete_min())
    print("Удаление максимума:", b1.delete_max())
    b = BinaryHeap.merge(b1, b2)
    print("Слияние куч:", b.a)

    l1 = LeftistHeap([7, 2, 9])
    l2 = LeftistHeap([4, 1, 6])

    print("\nЛЕВОСТОРОННЯЯ КУЧА")
    print("Минимум:", l1.find_min())
    print("Максимум:", l1.find_max())
    print("Удаление минимума:", l1.delete_min())
    print("Удаление максимума:", l1.delete_max())
    l = LeftistHeap.merge(l1, l2)
    print("Минимум после слияния:", l.find_min())
    print("Максимум после слияния:", l.find_max())
