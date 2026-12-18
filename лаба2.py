import random
from time import perf_counter


def products(n):
    ids = list(range(1, n + 1))
    random.shuffle(ids)
    names = ["Ноутбук", "Кабель", "Монитор", "Мышь"]
    return [{"id": x, "name": random.choice(names)} for x in ids]


def bubble(a):
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j]["id"] > a[j + 1]["id"]:
                a[j], a[j + 1] = a[j + 1], a[j]


def insertion(a):
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j]["id"] > x["id"]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x


def quick(a):
    stack = [(0, len(a) - 1)]
    while stack:
        left, right = stack.pop()
        i, j = left, right
        pivot = a[(left + right) // 2]["id"]
        while i <= j:
            while a[i]["id"] < pivot:
                i += 1
            while a[j]["id"] > pivot:
                j -= 1
            if i <= j:
                a[i], a[j] = a[j], a[i]
                i += 1
                j -= 1
        if left < j:
            stack.append((left, j))
        if i < right:
            stack.append((i, right))


def status_sort(logs):
    count = [0] * 500
    for log in logs:
        count[log["status"] - 100] += 1
    for i in range(1, 500):
        count[i] += count[i - 1]
    result = [None] * len(logs)
    for log in logs[::-1]:
        i = log["status"] - 100
        count[i] -= 1
        result[count[i]] = log
    return result


def ip_sort(logs):
    a = logs[:]
    for byte in (3, 2, 1, 0):
        buckets = [[] for _ in range(256)]
        for log in a:
            buckets[int(log["ip"].split(".")[byte])].append(log)
        a = [log for bucket in buckets for log in bucket]
    return a


def make_logs(n):
    result = []
    for _ in range(n):
        ip = ".".join(str(random.randint(0, 255)) for _ in range(4))
        result.append({"status": random.choice([200, 201, 400, 404, 500]), "ip": ip})
    return result


def time_sort(name, function, data):
    a = data[:]
    start = perf_counter()
    function(a)
    print(name, len(a), round(perf_counter() - start, 6), "сек")


random.seed(42)
all_products = products(1_000_000)
small_products = all_products[:10_000]

print("Первые товары:", all_products[:4])
print("Алгоритм              Количество       Время")
time_sort("Пузырьковая", bubble, small_products)
time_sort("Вставками", insertion, small_products)
time_sort("Быстрая", quick, all_products)

logs = make_logs(10_000)
start = perf_counter()
by_status = status_sort(logs)
print("Counting Sort", round(perf_counter() - start, 6), "сек")

start = perf_counter()
by_ip = ip_sort(logs)
print("Radix Sort", round(perf_counter() - start, 6), "сек")

report = status_sort(by_ip)
print("Первые строки отчета:")
for x in report[:10]:
    print(x)

try:
    input("Готово. Нажмите Enter...")
except EOFError:
    pass
