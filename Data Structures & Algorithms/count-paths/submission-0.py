class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # can be broken into subproblems
        # recurrence relationship: dfs(m + dm, n + dn)
        #   either move yields unique decision tree, but can cache on inputs
        # Top Down DP (Recursion with Caching)

        memo = [[-1] * (n + 1) for _ in range(m + 1)]       # memo[m][n] != -1 -> cached

        def dfs(cm: int, cn: int) -> int:
            if cm == m - 1 and cn == n - 1:
                return 1
            
            if cm == m or cn == n:
                return 0

            if memo[cm][cn] != -1:
                return memo[cm][cn]
            
            moves = ((1, 0), (0, 1))

            memo[cm][cn] = sum(dfs(cm + dm, cn + dn) for dm, dn in moves)

            return memo[cm][cn]
        
        return dfs(0, 0)
