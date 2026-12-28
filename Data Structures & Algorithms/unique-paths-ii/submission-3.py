class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        R = len(obstacleGrid)
        C = len(obstacleGrid[0])
        memo = {}

        def rec(r, c):
            if r < 0 or c < 0 or r >= R or c >= C:
                return 0
            if obstacleGrid[r][c] == 1:
                return 0
            if r == R-1 and c == C-1:
                return 1
            if (r,c) in memo:
                return memo[(r,c)]

            res = rec(r+1, c) + rec(r, c+1)
            memo[(r,c)] = res
            return res
        
        return rec(0, 0)
        