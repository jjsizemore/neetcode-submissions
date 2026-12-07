class Solution:
    def climbStairs(self, n: int) -> int:
        # Dynamic Programming (space optimized)
        one, two = 1, 1                         # ways to reach prev step

        # at any step, num of ways depends on prev two steps

        # only have to go up to step n - 2, only 2 ways to go from there
        for i in range(n - 1):
            one, two = one + two, one

        return one
