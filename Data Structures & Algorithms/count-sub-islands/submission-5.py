sys.setrecursionlimit(10**6)

class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        R, C = len(grid1), len(grid1[0])

        def dfs(r, c):
            if r < 0 or c < 0 or r > R-1 or c > C-1 or grid2[r][c] == 0:
                return True
            
            grid2[r][c] = 0
            res = grid1[r][c] == 1
            res = res & dfs(r+1, c)
            res = res & dfs(r-1, c)
            res = res & dfs(r, c+1)
            res = res & dfs(r, c-1)

            return res 

        res = 0
        for r in range(R):
            for c in range(C):
                if grid2[r][c] == 1:
                    if dfs(r,c):
                        res += 1
            
        return res