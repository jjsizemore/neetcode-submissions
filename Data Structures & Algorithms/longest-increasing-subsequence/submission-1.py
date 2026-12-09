class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # DP Bottom Up
        # LIS[i] = length of LIS starting at i
        # right to left, for each i, check all nums[j] (i < j < len(nums))
        # if nums[i] < nums[j] update LIS[i] to max(LIS[i], LIS[j] + 1)
        # return max(LIS)

        n = len(nums)
        LIS = [1] * n

        for i in reversed(range(n)):
            for j in range(i + 1, n):
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], LIS[j] + 1)

        return max(LIS)

        # [5,15,10]
        # i = 2, j = 3
        # LIS[2] = 1
        # i = 1, j = 2
        # LIS[1] = 1
        # i = 0, j = 1
        # LIS[0] = 2
        # Time  O(n^2)
        # Space O(n)
