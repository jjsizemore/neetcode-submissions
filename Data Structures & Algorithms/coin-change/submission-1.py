class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Top Down DP
        # Time O(n * t) - n is len(coins), t is amount
        # Space O(t)
        # Recursive Decision Tree
        # At each step, we have n coins, branch into paths for coins <= remaining amount
        # Recurrence relation: min(1 + dfs(amount - coins[i]))
        # if amount == 0, return 0
        # cache seen amount values

        cache = {}

        def dfs(amount: int) -> int:
            if amount == 0:
                return 0

            res = math.inf

            if amount in cache:
                return cache[amount]

            for coin in coins:
                if coin <= amount:
                    res = min(res, 1 + dfs(amount - coin))

            cache[amount] = res
            return res

        minCoins = dfs(amount)
        
        return -1 if minCoins == math.inf else minCoins
    

