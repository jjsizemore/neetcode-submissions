class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # maintain array sub
        # after processing any prefix of nums:
        #   sub[k] = smallest tail for an IS of length k + 1
        #   len(sub) is the largest subsequence achievable
        #   sub is sorted in increasing order, allowing binary search
        # iterate through nums
        #   for nums[i], search for first idx where sub[idx] >= nums[i]
        #   if none are biggger (l == len(sub)), append nums[i]
        #   otherwise, replace sub[l] with nums[i]
        # total length of sub will be LIS

        sub = []

        for num in nums:
            l, r = 0, len(sub)

            # Find first index where sub[index] >= num
            while l < r:
                mid = (r - l) // 2 + l

                if sub[mid] < num:
                    l = mid + 1
                else:
                    r = mid

            if l == len(sub):
                sub.append(num)
            else:
                sub[l] = num
        
        return len(sub)

        # Time O(nlogn)
        # Space O(n)