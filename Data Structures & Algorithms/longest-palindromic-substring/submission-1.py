class Solution:
    def longestPalindrome(self, s: str) -> str:
        


        def expand(L, R): # (len, (L, R))
            if L < 0 or R > len(s)-1:
                return (L+1, R-1)
            if s[L] != s[R]:
                return (L+1, R-1)

            res = expand(L-1, R+1)
            return res

        maxLen = 0
        res = ""
        for i in range(len(s)):
            r = expand(i, i)
            L, R = r[0], r[1]
            if R - L + 1 > maxLen:
                maxLen = R-L+1
                res = s[L:R+1]

            r = expand(i, i+1)
            L, R = r[0], r[1]
            if R - L + 1 > maxLen:
                maxLen = R-L+1
                res = s[L:R+1]

        return res

        