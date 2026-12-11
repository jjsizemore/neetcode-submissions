from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # can be broken into subproblems
        # recurrence relationship: dfs(m + dm, n + dn)
        #   either move yields unique decision tree, but can cache on inputs
        # Top Down DP (Recursion with Caching)

        @cache
        def dfs(cm: int, cn: int) -> int:
            if cm == m - 1 and cn == n - 1:
                return 1
            
            if cm == m or cn == n:
                return 0
            
            moves = ((1, 0), (0, 1))

            return sum(dfs(cm + dm, cn + dn) for dm, dn in moves)
        
        return dfs(0, 0)
