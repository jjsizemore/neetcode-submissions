class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Bottom Up DP
        # If we know min coins needed to make amount - coin
        # we can make amount with 1 more coin
        # dp[a] = min coins to make a

        dp = [amount + 1] * (amount + 1)        # amount + 1 will indicate not possible
        dp[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    # dp[a] may already be smaller because of another coin combo
                    dp[a] = min(dp[a], dp[a - c] + 1)
        
        return dp[amount] if dp[amount] != amount + 1 else -1

        # Time O(t * n) - t = amount, n = len(coins)
        # Space O(t)
