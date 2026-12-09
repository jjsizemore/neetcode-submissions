class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Top Down DP (Recursion w/ Caching)
        # iterate through the string, pick a string from wordDict that matches a portion
        # recurse through rest

        cache = {len(s): True}

        def dfs(i: int) -> bool:
            if i in cache:
                return cache[i]
            
            for w in wordDict:
                wLen = len(w)
                # word matches start & rest is valid
                if w == s[i:i+wLen] and dfs(i + wLen):
                    cache[i] = True
                    return True
            cache[i] = False
            return False

        return dfs(0)

        # Time O(n * m)