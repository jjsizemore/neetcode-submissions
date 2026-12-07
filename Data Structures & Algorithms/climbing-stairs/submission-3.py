class Solution:
    def climbStairs(self, n: int) -> int:
        count = 0
        cache= {}

        def climb(numLeft: int) -> int:
            if numLeft <= 1:
                return 1

            if numLeft not in cache:
                cache[numLeft] = climb(numLeft - 1) + climb(numLeft - 2)
            
            return cache[numLeft]

        return climb(n)
