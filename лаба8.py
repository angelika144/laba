import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

R, B = 1, 0


class N:
    __slots__ = "k", "c", "l", "r", "p"

    def __init__(s, k, c=R):
        s.k, s.c, s.l, s.r, s.p = k, c, None, None, None


class RB:
    def __init__(s):
        s.N = N(None, B)
        s.r = s.N

    def rot(s, x, L):
        y = x.r if L else x.l
        if L:
            x.r = y.l
        else:
            x.l = y.r
        c = y.l if L else y.r
        if c is not s.N: c.p = x
        y.p = x.p
        if x.p is s.N:
            s.r = y
        elif x is x.p.l:
            x.p.l = y
        else:
            x.p.r = y
        if L:
            y.l = x
        else:
            y.r = x
        x.p = y

    def find(s, k):
        x = s.r
        while x is not s.N and x.k != k:
            x = x.l if k < x.k else x.r
        return x

    def insert(s, k):
        if s.find(k) is not s.N: return
        z = N(k);
        z.l = z.r = s.N;
        y = s.N;
        x = s.r
        while x is not s.N:
            y = x
            x = x.l if k < x.k else x.r
        z.p = y
        if y is s.N:
            s.r = z
        elif k < y.k:
            y.l = z
        else:
            y.r = z
        while z.p.c == R:
            L = z.p is z.p.p.l
            u = z.p.p.r if L else z.p.p.l
            if u.c == R:
                z.p.c = u.c = B
                z.p.p.c = R
                z = z.p.p
            else:
                if z is (z.p.r if L else z.p.l):
                    z = z.p
                    s.rot(z, L)
                z.p.c = B
                z.p.p.c = R
                s.rot(z.p.p, not L)
        s.r.c = B

    def tr(s, u, v):
        if u.p is s.N:
            s.r = v
        elif u is u.p.l:
            u.p.l = v
        else:
            u.p.r = v
        v.p = u.p

    def delete(s, k):
        z = s.find(k)
        if z is s.N: return
        y, c = z, z.c
        if z.l is s.N:
            x = z.r;
            s.tr(z, z.r)
        elif z.r is s.N:
            x = z.l;
            s.tr(z, z.l)
        else:
            y = z.r
            while y.l is not s.N: y = y.l
            c = y.c;
            x = y.r
            if y.p is z:
                x.p = y
            else:
                s.tr(y, y.r)
                y.r = z.r
                y.r.p = y
            s.tr(z, y)
            y.l = z.l
            y.l.p = y
            y.c = z.c
        if c == B: s.fix(x)

    def fix(s, x):
        while x is not s.r and x.c == B:
            L = x is x.p.l
            w = x.p.r if L else x.p.l
            if w.c == R:
                w.c = B;
                x.p.c = R;
                s.rot(x.p, L)
                w = x.p.r if L else x.p.l
            i = w.l if L else w.r
            o = w.r if L else w.l
            if i.c == B and o.c == B:
                w.c = R;
                x = x.p
            else:
                if o.c == B:
                    i.c = B;
                    w.c = R;
                    s.rot(w, not L)
                    w = x.p.r if L else x.p.l
                    i = w.l if L else w.r
                    o = w.r if L else w.l
                w.c = x.p.c
                x.p.c = B
                o.c = B
                s.rot(x.p, L)
                x = s.r
        x.c = B


def viz(t, title="Red-Black Tree"):
    if t.r is t.N:
        print("(дерево пусто)")
        return

    pos, cnt, md = {}, [0], [0]

    def assign(n, d):
        if n is t.N: return
        assign(n.l, d + 1)
        pos[n] = (cnt[0], -d)
        cnt[0] += 1
        md[0] = max(md[0], d)
        assign(n.r, d + 1)

    assign(t.r, 0)

    if not pos: return

    min_x = min(p[0] for p in pos.values())
    max_x = max(p[0] for p in pos.values())
    min_y = min(p[1] for p in pos.values())
    max_y = max(p[1] for p in pos.values())

    cx = (min_x + max_x) / 2
    cy = (min_y + max_y) / 2

    w = max(max_x - min_x, 4) + 2
    h = max(max_y - min_y, 3) + 2

    fig, ax = plt.subplots(figsize=(max(5, min(14, w * 0.8)),
                                    max(4, min(10, h * 1.2))))

    def draw(n):
        if n is t.N: return
        x, y = pos[n]

        for c in (n.l, n.r):
            if c is not t.N:
                cx_child, cy_child = pos[c]
                ax.plot([x, cx_child], [y, cy_child], color="black", lw=1.2, zorder=1)

        draw(n.l)

        node_color = "#e53935" if n.c == R else "#212121"

        ax.add_patch(patches.Circle((x, y), 0.35, facecolor=node_color, edgecolor="black", lw=1.0, zorder=2))
        ax.text(x, y, str(n.k), ha="center", va="center", color="white", fontsize=9, fontweight="bold", zorder=3)

        draw(n.r)

    draw(t.r)
    ax.set_title(title, fontsize=12)

    ax.set_xlim(cx - w / 2, cx + w / 2)
    ax.set_ylim(cy - h / 2, cy + h / 2)

    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    tree = RB()

    print("=== Вставка ===")
    for v in [20, 10, 40, 30, 50, 25, 60, 5, 55, 4]:
        tree.insert(v)
        print(f"insert({v})")
        viz(tree, f"После вставки {v}")

    print("\n=== Удаление ===")
    for v in [10, 30]:
        tree.delete(v)
        print(f"delete({v})")
        viz(tree, f"После удаления {v}")

    print("\nГотово! Закрывайте окна для перехода к следующему шагу.")