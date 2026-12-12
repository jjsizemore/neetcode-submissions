class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Top Down DP (Recursion w/ Caching)
        # Recursive fn that iterates through both strings
        # 2 choices:
        #   - chars match, increment indices and recurse forward & extend subsequence
        #   - no match, advance 1 index at a time & recursively find the longest subsequence
        # Recurrence rel: dfs(i + 1, j + 1) + 1 or dfs(i + 1, j) / dfs(i, j + 1)
        # Base case: i >= m or j >= n: return 0
        # Recursive fn returns longest common subsequence

        m, n = len(text1), len(text2)
        memo = [[-1] * (n + 1) for _ in range(m + 1)]         # memo[i][j] = memo for dfs(i, j)

        # returns length of common subsequence starting at i/j
        def dfs(i: int, j: int) -> int:
            if i >= m or j >= n:
                return 0
            
            if memo[i][j] != -1:
                return memo[i][j]

            if text1[i] == text2[j]:
                memo[i][j] = dfs(i + 1, j + 1) + 1
            else:
                memo[i][j] = max(dfs(i + 1, j), dfs(i, j + 1))
            return memo[i][j]

        return dfs(0, 0)
        # Time O(m * n) n = len(text1), m = len(text2)
        # Space O(m * n)
