class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # have to check all chars, looking for longest -> DP
        # Top Down (Recursion w/ Cache)
        # recurrence rel: max(dfs(i)) + 1
        # an elem adds to an increasing subsequence of elems if it's smaller than the start elem
        # dp[i] = longest increasing subsequence from this index
        # dp[len(nums)] = 0
        # dp[i] = max(dp[j:] + 1), i < j < len(nums), where nums[i] < nums[j]
        
        dp = [-1] * len(nums)

        def dfs(i: int) -> int:
            if dp[i] != -1:           # index has already been evaluated
                return dp[i]

            maxLen = 1
            
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    maxLen = max(maxLen, dfs(j) + 1)
            dp[i] = maxLen
            return dp[i]
        
        for i in range(len(nums)):
            dfs(i)

        return max(dp)

        # [5,15,10]
        # dp = [1,1,1]
        # dfs(0)
        # maxLen = 1
        # j = [1, 2]
        # dfs(1) = 1
        # dfs(0) = dfs(1) + 1 = 2
        # Time O(n^2)
        # Space O(n)
        