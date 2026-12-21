total = 0
sq_sum = 0
while True:
    num = int(input())
    total += num
    sq_sum += num ** 2
    if total == 0:
        break
print(sq_sum)