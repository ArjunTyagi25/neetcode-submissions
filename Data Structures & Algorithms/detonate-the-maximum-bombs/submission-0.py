class Solution:
    def maximumDetonation(self, bombs: List[List[int]]) -> int:
        n = len(bombs)
        adjList = { i : set() for i in range(n) }

        for i in range(n):
            x_i, y_i, r_i = bombs[i][0], bombs[i][1], bombs[i][2]
            for j in range(i+1, n):
                x_j, y_j, r_j = bombs[j][0], bombs[j][1], bombs[j][2]

                dist = pow(x_i - x_j, 2) + pow(y_i - y_j, 2)

                if dist <= r_i * r_i:
                    adjList[i].add(j)
                if dist <= r_j * r_j:
                    adjList[j].add(i)

        def dfs(i, visited):
            if not adjList[i]:
                return 0

            res = 0
            for nextBomb in adjList[i]:
                if nextBomb not in visited:
                    visited.add(nextBomb)
                    res += 1 + dfs(nextBomb, visited)

            return res

        res = 0
        for i in range(n):
            res = max(res, 1 + dfs(i, {i}))

        return res
