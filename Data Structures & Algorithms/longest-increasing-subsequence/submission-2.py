from bisect import bisect_left
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # track smallest tails in an array sub
        # sub[k] is the smallest tail of all increasing subsequences of length k + 1
        sub = []
        sub.append(nums[0])

        for i in range(len(nums)):
            l, r = 0, len(sub)

            if sub[-1] < nums[i]:
                sub.append(nums[i])
                continue

            # picks first index where num[i] occurs
            idx = bisect_left(sub, nums[i])
            sub[idx] = nums[i]

        return len(sub)

        # Time O(nlogn), n = len(nums)
        #   run on n elems, binary search n elems for each
        # Space O(n)
