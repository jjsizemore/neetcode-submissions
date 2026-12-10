class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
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