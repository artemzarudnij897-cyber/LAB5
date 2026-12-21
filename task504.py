first = input().strip().lower()
second = input().strip().lower()
is_english = all(("a" <= ch <= "z") or ch == "-" for ch in first + second)
print(is_english and sorted(first) == sorted(second))