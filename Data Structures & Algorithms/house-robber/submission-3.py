class Solution:
    def rob(self, nums: List[int]) -> int:
        # at any house we only care about:
        #   best result up to prev house
        #   best result up to house before that
        # either skip cur and take prev or take cur + house before prev

        rob1, rob2 = 0, 0                           # best til 2 back, 1 back

        for i in range(len(nums)):
            newRob = max(rob1 + nums[i], rob2)
            rob2, rob1 = newRob, rob2

        return newRob

        # Time  O(n)
        # Space O(1)