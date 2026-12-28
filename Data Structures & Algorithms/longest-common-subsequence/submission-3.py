class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        def rec(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if (i,j) in memo:
                return memo[(i,j)]

            res = 0
            if text1[i] == text2[j]:
                res = 1 + rec(i+1, j+1)
            else:
                res = max(rec(i+1, j), rec(i, j+1))
            memo[(i,j)] = res
            return res

        return rec(0, 0)