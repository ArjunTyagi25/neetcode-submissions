class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()

        # Step 1: Collect all rotten oranges
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))

        time = -1
        while q:
            for _ in range(len(q)):
                # Change the fresh orange to rotten orange
                currR, currC = q.popleft()

                # Add nearby fresh oranges
                for dr, dc in [[1,0], [-1,0], [0,1], [0,-1]]:
                    nr = currR + dr
                    nc = currC + dc

                    if nr >= 0 and nc >= 0 and nr <= ROWS-1 and nc <= COLS-1 and grid[nr][nc] == 1:
                        q.append((nr,nc))
                        grid[nr][nc] = 2

            time += 1

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1

        if time == -1:
            return 0
        return time
