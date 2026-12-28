class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        ROWS, COLS = len(dungeon), len(dungeon[0])
        memo = {}

        def rec(r, c):
            if r > ROWS-1 or c > COLS-1:
                return float('inf')
            if r == ROWS-1 and c == COLS-1:
                return max(1, 1 - dungeon[r][c])
            if (r,c) in memo:
                return memo[(r,c)]

            res = max(1, min(rec(r+1, c), rec(r, c+1)) - dungeon[r][c])
            memo[(r,c)] = res
            return res

        return rec(0,0)
