class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        memo = {}
        def rec(i, j):
            if j == len(t):
                return 1
            if i == len(s):
                return 0
            if (i,j) in memo:
                return memo[(i,j)]

            res = rec(i+1, j)
            if s[i] == t[j]:
                res += rec(i+1, j+1)
            memo[(i,j)] = res
            return res

        return rec(0, 0)