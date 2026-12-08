class Solution:
    def longestPalindrome(self, s: str) -> str:
        # iterate over each char in s 
        # odd len: take that char as the middle of a potential palindrome
        # even len: middle is i & i + 1
        # extend left and right as long as they're the same char
        
        res, resLen = 0, 1

        n = len(s)
        starts = [(0, 0), (0, 1)]                       # odd len and even len lr starts

        for i in range(n):
            for dl, dr in starts:
                l, r = i + dl, i + dr
                
                while 0 <= l and r < n and s[l] == s[r]:
                    curLen = r - l + 1
                    if curLen > resLen:
                        resLen = curLen
                        res = l
                    l -= 1
                    r += 1

        return s[res:res+resLen]

        # Time  O(n^2)  - iterate through each elem, checking up to each other elem
        # Space O(1)    - O(n) space for output string, but constant auxiliary space