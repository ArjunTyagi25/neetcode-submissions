class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()

        if grid[0][0] != 0:
            return -1
        q.append((0,0))
        visited.add((0,0))
        res = 1

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                if (r,c) == (ROWS-1, COLS-1):
                    return res

                for dr,dc in [[-1,0], [-1,1], [0,1], [1,1], [1,0], [1,-1], [0,-1], [-1,-1]]:
                    nr = r + dr
                    nc = c + dc

                    if nr >= 0 and nc >= 0 and nr <= ROWS-1 and nc <= COLS-1 and grid[nr][nc] == 0 and (nr,nc) not in visited:
                        q.append((nr,nc))
                        visited.add((nr,nc))

            res += 1

        return -1