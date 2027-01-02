class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS = len(heights)
        COLS = len(heights[0])

        minHeap = [(0, (0,0))] 
        visited = set()

        while minHeap:
            currEffort, (r,c) = heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            visited.add((r,c))

            if (r, c) == (ROWS-1, COLS-1):
                return currEffort

            for (dr,dc) in [(1,0), (-1,0), (0,1), (0,-1)]:
                nr = r + dr
                nc = c + dc      

                if nr >= 0 and nc >= 0 and nr < ROWS and nc < COLS and (nr,nc) not in visited:
                    effort = abs(heights[r][c] - heights[nr][nc])
                    heapq.heappush(minHeap, (max(currEffort, effort), (nr,nc)))

