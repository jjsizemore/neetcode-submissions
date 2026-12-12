class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Top Down DP (Recursion w/ Caching)
        # Recursive fn that iterates through both strings
        # 2 choices:
        #   - chars match, increment indices and recurse forward & extend subsequence
        #   - no match, advance 1 index at a time & recursively find the longest subsequence
        # Recurrence rel: dfs(i1 + 1, i2 + 1) + 1 or dfs(i1 + 1, i2) / dfs(i1, i2 + 1)
        # Base case: i1 >= n1 or i2 >= n2: return 0
        # Recursive fn returns longest common subsequence

        n1, n2 = len(text1), len(text2)
        memo = [[-1] * (n2 + 1) for _ in range(n1 + 1)]         # memo[i1][i2] = memo for dfs(i1, i2)

        res = 0

        # returns length of common subsequence starting at i1/i2
        def dfs(i1: int, i2: int) -> int:
            if i1 >= n1 or i2 >= n2:
                return 0
            
            if memo[i1][i2] != -1:
                return memo[i1][i2]

            if text1[i1] == text2[i2]:
                memo[i1][i2] = dfs(i1 + 1, i2 + 1) + 1
            else:
                memo[i1][i2] = max(dfs(i1 + 1, i2), dfs(i1, i2 + 1))
            nonlocal res
            res = max(res, memo[i1][i2])
            return memo[i1][i2]

        dfs(0, 0)

        return res
