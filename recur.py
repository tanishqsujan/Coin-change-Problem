def count(coins, n, sum):
    
    #If sum is 0 then there is 1 solution (do not include any coin)
    if sum == 0:
        return 1
    
    #If sum is less then 0 then no solution exists
    if sum < 0:
        return 0
    
    if (n <= 0):
        return 0
    
    #count is sum of solutions (i) including coins[n-1] (ii) excluding coins[n-1]
    return count(coins, n - 1, sum) + count(coins, n, sum-coins[n-1])

coins = [1, 2, 2]
n = len(coins)
print(count(coins, n, 4))