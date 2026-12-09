class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # incl. an elem in the product means multiplying it by the existing product
        # recurrence rel: max(curProd, curProd * nums[l - 1], curProd * nums[r + 1])
        # have to try all combos because of possible double negation
        
        res = nums[0]
        curMin, curMax = 1, 1

        for num in nums:
            tmp = curMax * num                  # about to change curMax -- need orig for curMin
            curMax = max(num * curMax, num * curMin, num)
            curMin = min(tmp, num * curMin, num)
            res = max(res, curMax)

        return res