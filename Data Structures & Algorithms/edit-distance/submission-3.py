class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}
        def rec(i, j):
            if i == len(word1) and j != len(word2):
                return len(word2) - j
            if i != len(word1) and j == len(word2):
                return len(word1) - i
            if i == len(word1) and j == len(word2):
                return 0

            if (i,j) in memo:
                return memo[(i,j)]
            res = 0
            if word1[i] == word2[j]:
                res = rec(i+1, j+1)
            else:
                res = 1 + min(rec(i+1, j), rec(i, j+1), rec(i+1, j+1))
            memo[(i,j)] = res
            return res

        return rec(0, 0)
        