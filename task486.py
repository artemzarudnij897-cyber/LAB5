a, b, c = [int(x) for x in input().split()]
grid = [[[0 for _ in range(c)] for _ in range(b)] for _ in range(a)]
print(grid)