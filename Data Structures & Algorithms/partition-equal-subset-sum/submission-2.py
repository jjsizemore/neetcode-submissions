class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # goal is subsets with equal sums
        # sum(nums) must be even for this to be true
        # iterate through nums, for each, try and build a sum that equals half sum(nums)
        # recurrence relationship -> dfs(i, sum) where i = index to process
        # if sum * 2 = total: return True
        # if i == len(nums): return False
        # 
        # sum += nums[i] -> if dfs(i + 1, sum) return True
        # 
        # else, for i in range(len(nums)) not in set, set.add(i) dfs(set) set.pop(i)

        total = sum(nums)

        if total % 2:
            return False
        
        target = total // 2

        memo = [[-1] * (target + 1) for _ in range(len(nums) + 1)]          # memo[i][remaining] = cached retVal

        def dfs(i: int, remaining: int) -> bool:
            if remaining == 0:
                return True
            if i == len(nums) or remaining < 0:
                memo[i][remaining] = False
                return False

            if memo[i][remaining] != -1:
                return memo[i][remaining]
            
            memo[i][remaining] = dfs(i + 1, remaining) or dfs(i + 1, remaining - nums[i])
            
            return memo[i][remaining]
        
        return dfs(0, target)