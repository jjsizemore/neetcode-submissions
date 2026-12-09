class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Top Down DP (Recursion w/ Caching)
        # iterate through the string, pick a string from wordDict that matches a portion
        # recurse through rest

        cache = {}

        def dfs(i: int) -> bool:
            if i == len(s):
                return True

            if i in cache:
                return cache[i]
            
            for w in wordDict:
                wLen = len(w)

                if w == s[i:i+wLen] and dfs(i + wLen):    # word matches start & rest is valid
                    cache[i] = True
                    return True
            cache[i] = False
            return False

        return dfs(0)