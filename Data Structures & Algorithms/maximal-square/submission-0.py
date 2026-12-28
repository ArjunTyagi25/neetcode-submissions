class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        R, C = len(matrix), len(matrix[0])
        memo = {}

        def rec(r, c):
            if r > R-1 or c > C-1 or matrix[r][c] == "0":
                return 0
            if (r,c) in memo:
                return memo[(r,c)]

            res = 1 + min(rec(r+1, c), rec(r, c+1), rec(r+1, c+1))
            memo[(r,c)] = res
            
            return res

        res = 0
        for r in range(R):
            for c in range(C):
                res = max(res, rec(r,c))

        return res*res