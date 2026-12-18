def print_table(rows, row_labels, column_labels, corner):
    width = max(
        3,
        *(len(str(label)) for label in column_labels),
        *(len(str(value)) for row in rows for value in row),
    )
    label_width = max(len(corner), *(len(str(label)) for label in row_labels))
    print("    " + f"{corner:>{label_width}}" + "   "
          + "  ".join(f"{label:>{width}}" for label in column_labels))
    for label, row in zip(row_labels, rows):
        print("    " + f"{label:>{label_width}}" + "   "
              + "  ".join(f"{value:>{width}}" for value in row))


def min_coins(coins, amount):
    dp = [float('inf')] * (amount + 1)
    prev_coin = [0] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                prev_coin[i] = coin

    if dp[amount] == float('inf'):
        return -1

    combination = []
    current = amount

    while current > 0:
        coin = prev_coin[current]
        combination.append(coin)
        current -= coin

    print(f"Как составлена сумма: {' + '.join(map(str, combination))} = {amount}")

    return dp[amount], combination


def longest_common_subsequence(a, b):
    n = len(a)
    m = len(b)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    print("\nТаблица промежуточных результатов:")
    print_table(dp, ["∅", *a], ["∅", *b], "A\\B")

    subsequence = []
    i, j = n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            subsequence.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    sequence = "".join(reversed(subsequence))
    print(f"Общая подпоследовательность: {sequence or 'отсутствует'}")

    return dp[n][m]


def min_path_sum(grid):
    n = len(grid)
    m = len(grid[0])

    dp = [[0] * m for _ in range(n)]

    dp[0][0] = grid[0][0]

    for j in range(1, m):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    for i in range(1, n):
        dp[i][0] = dp[i - 1][0] + grid[i][0]

    for i in range(1, n):
        for j in range(1, m):
            dp[i][j] = grid[i][j] + min(
                dp[i - 1][j],
                dp[i][j - 1]
            )

    row_labels = list(range(1, n + 1))
    column_labels = list(range(1, m + 1))
    print("Исходная матрица:")
    print_table(grid, row_labels, column_labels, "№")

    print("\nМатрица минимальных стоимостей:")
    print_table(dp, row_labels, column_labels, "№")

    return dp[n - 1][m - 1]


def main():
    print("ЗАДАЧА 1. РАЗМЕН МОНЕТ")

    coin_tests = [
        ([1, 3, 4], 6),
        ([1, 2, 5], 11),
        ([2, 5, 10], 20),
        ([1, 5, 10, 25], 30),
        ([3, 5], 7)
    ]

    for i, (coins, amount) in enumerate(coin_tests, 1):
        print(f"\nТест {i}")
        print(f"Номиналы монет: {coins}")
        print(f"Необходимая сумма: {amount}")

        result = min_coins(coins, amount)

        if result == -1:
            print("Результат: составить сумму невозможно")
        else:
            count, combination = result
            print(f"Минимальное количество монет: {count}")
            print(f"Использованные монеты: {combination}")


    print("\n" + "─" * 48)
    print("ЗАДАЧА 2. НАИБОЛЬШАЯ ОБЩАЯ ПОДПОСЛЕДОВАТЕЛЬНОСТЬ")

    lcs_tests = [
        ("ABCBDAB", "BDCABA"),
        ("ABC", "ABC"),
        ("ABC", "DEF"),
        ("AGGTAB", "GXTXAYB"),
        ("HELLO", "YELLOW")
    ]

    for i, (a, b) in enumerate(lcs_tests, 1):
        print(f"\nТест {i}")
        print(f"Первая строка: {a}")
        print(f"Вторая строка: {b}")

        result = longest_common_subsequence(a, b)

        print(f"Длина наибольшей общей подпоследовательности: {result}")


    print("\n" + "─" * 48)
    print("ЗАДАЧА 3. МИНИМАЛЬНАЯ СТОИМОСТЬ ПУТИ")

    path_tests = [
        [[1, 3, 1], [1, 5, 1], [4, 2, 1]],
        [[1, 2, 3], [4, 5, 6]],
        [[5]],
        [[1, 2], [1, 1]],
        [[1, 1, 1], [9, 9, 1], [1, 1, 1]]
    ]

    for i, grid in enumerate(path_tests, 1):
        print(f"\nТест {i}")

        result = min_path_sum(grid)

        print(f"Минимальная стоимость пути: {result}")


if __name__ == "__main__":
    main()