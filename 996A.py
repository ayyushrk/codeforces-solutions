coins = [100, 20, 10, 5, 1]
n = int(input())

count = 0
for coin in coins:
    count += n // coin
    n %= coin

print(count)
