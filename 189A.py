def min_coins(coins, target):
    dp = [float('inf')] * (target + 1)
    dp[0] = 0
    
    for amount in range(1, target + 1):
        for coin in coins:
            if amount - coin >= 0:
                dp[amount] = min(dp[amount], 1 + dp[amount - coin])
                print(dp)
    return dp[target] if dp[target] != float('inf') else -1

print(min_coins([1, 2, 5], 11))
