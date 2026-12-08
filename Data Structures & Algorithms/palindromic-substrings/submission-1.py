class Solution:
    def countSubstrings(self, s: str) -> int:
        # iterate through chars
        # odd len: starting at the char, expand outward
        # even len: starting at i & i + 1, expand outward
        # if bounds are valid and match, increment res

        res = 0
        n = len(s)
        starts = ((0,0),(0,1))

        for i in range(n):
            for dl, dr in starts:
                l, r = i + dl, i + dr
                while 0 <= l and r < n and s[l] == s[r]:
                    res += 1
                    l -= 1
                    r += 1
        return res

        # Time  O(n^2)  - for each elem, check each other
        # Space O(1)    - only const space needed for aux & output