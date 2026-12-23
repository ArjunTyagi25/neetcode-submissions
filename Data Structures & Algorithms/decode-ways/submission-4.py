class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}
        def rec(i):
            if i >= len(s):
                return 1

            if i in memo:
                return memo[i]

            res = 0
            if s[i] != "0":
                res += rec(i+1)
            if i < len(s)-1 and 10 <= int(s[i:i+2]) <= 26:
                res += rec(i+2)

            memo[i] = res
            return res

        return rec(0)


# 13098
