class Solution:
    def numDecodings(self, s: str) -> int:
        # Top Down DP with cache
        # iterate through chars
        # for each char, either take it as a single digit or combine it with the next
        #   recurrence relationship -> dfs(i + 1) + dfs(i + 2)
        # not every 2 digit number or num with leading 0 is valid


        res = 0
        validTens = set(['1', '2'])
        

        def dfs(i: int, cache: dict) -> int:         # return # of valid ways remaining string can be divided
            if i == len(s):             # successful decoding path complete
                return 1
            if s[i] == '0':             # alone 0s & leading 0s invalid
                return 0
            if i in cache:
                return cache[i]
            
            ways = dfs(i + 1, cache)

            if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                ways += dfs(i + 2, cache)
            cache[i] = ways
            return ways

        return dfs(0, {})
        # Time  O(n)
        # Space O(n)