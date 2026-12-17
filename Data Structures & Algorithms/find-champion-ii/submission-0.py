class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        adjList = {i : [] for i in range(n)}
        inDegree = [0] * n
        for strongTeam, weakTeam in edges:
            adjList[weakTeam].append(strongTeam)
            inDegree[strongTeam] += 1

        q = deque()
        for i in range(n):
            if inDegree[i] == 0:
                q.append(i)

        res = {i : set() for i in range(n)}

        while q:
            weakerTeam = q.popleft()

            for strongerTeam in adjList[weakerTeam]:
                res[strongerTeam] = res[strongerTeam] | res[weakerTeam]
                res[strongerTeam].add(weakerTeam)
                inDegree[strongerTeam] -= 1
                if inDegree[strongerTeam] == 0:
                    q.append(strongerTeam)

        final_res = []
        for i in range(n):
            if len(res[i]) == n-1:
                final_res.append(i)

        if len(final_res) == 1:
            return final_res[0]
        else:
            return -1
