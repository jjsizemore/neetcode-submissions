class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Bottom Up DP (Recursion w/ Caching)
        # from back, iterate through chars
        # at each char, check for words that match
        # if char after is already flagged true, flag curChar true (rest is valid)


        dp = [False] * (len(s) + 1)
        dp[-1] = True

        for i in reversed(range(len(s))):
            for w in wordDict:
                if s[i:i + len(w)] == w and dp[i + len(w)]:
                    dp[i] = True
        return dp[0]

        # s = bob
        # [bo, b]
        # dp = [T, F, T, T]


        # Time O(n * m * t)
        #   n = len(s)  - runs on up to each char
        #   m = # words - runs on up to all words per char
        #   t = len of longest in wordDict - comparison runs for each char in wordDict word against s substring
        # Space O(n) - dp stores at most n + 1 keys