def is_subset(big, small):
    table = set(big) 
    return all(x in table for x in small)


def first_unique(s):
    table = {}

    for ch in s:
        table[ch] = table.get(ch, 0) + 1

    for ch in s:
        if table[ch] == 1:
            return ch

    return None


def longest_palindrome(s):
    table = {}

    for ch in s:
        table[ch] = table.get(ch, 0) + 1

    length = 0
    has_odd = False

    for count in table.values():
        length += (count // 2) * 2
        if count % 2:
            has_odd = True

    if has_odd:
        length += 1

    return length


def is_anagram(s, t):
    if len(s) != len(t):
        return False

    table = {}

    for ch in s:
        table[ch] = table.get(ch, 0) + 1

    for ch in t:
        if ch not in table:
            return False

        table[ch] -= 1

        if table[ch] < 0:
            return False

    return True

print("A. Подмножество:")
print(is_subset(["a", "b", "c", "d", "e", "f"], ["b", "d", "f"]))
print(is_subset(["a", "b", "c", "d", "e", "f"], ["b", "d", "f", "h"]))

print("\nB. Первый неповторяющийся символ:")
print(first_unique("minimum"))

print("\nC. Самый длинный палиндром:")
tests_c = [
    "aAbBABba",
    "abcdefghijklmnoPQrstuvwxyz",
    "wasitacaroracatisaw",
    "bbbabab",
    "abcdeedcba",
    "looooooongestpalindrOme",
    "abcdeedcbaxyz"
]

for s in tests_c:
    print(f'"{s}" -> {longest_palindrome(s)}')


print("\nD. Анаграммы:")
tests_d = [
    ("нора", "рано"),
    ("монета", "отмена"),
    ("мышка", "камыш"),
    ("тормони", "монитор"),
    ("тоемони", "монитор")
]

for s, t in tests_d:
    print(f'"{s}", "{t}" -> {is_anagram(s, t)}')
