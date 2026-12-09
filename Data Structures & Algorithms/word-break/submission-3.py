class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Top Down DP (Recursion w/ Caching)
        # iterate through the string, pick a string from wordDict that matches a portion
        # recurse through rest

        cache = {len(s): True}  # saves valid result from key index onward

        def dfs(i: int) -> bool:
            if i in cache:
                return cache[i]
            
            for w in wordDict:
                wLen = len(w)
                # word matches start & rest is valid
                # slicing doesn't cause index error, just returns available chars if end is past string length
                if w == s[i:i+wLen] and dfs(i + wLen):
                    cache[i] = True
                    return True
            cache[i] = False
            return False

        return dfs(0)

        # Time O(n * m * t)
        #   n = len(s)  - runs on up to each char
        #   m = # words - runs on up to all words per char
        #   t = len of longest in wordDict - comparison runs for each char in wordDict word against s substring
        # Space O(n) - cache stores at most n + 1 keys