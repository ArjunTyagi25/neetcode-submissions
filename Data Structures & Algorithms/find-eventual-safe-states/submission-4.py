from collections import deque

class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        adjList = { i : [] for i in range(n)}
        outDegree = [0] * n

        for i in range(n):
            for dest in graph[i]:
                adjList[dest].append(i)
                outDegree[i] += 1

        q = deque()
        visited = set()
        safeNodes = [False] * n

        for i in range(n):
            if outDegree[i] == 0:
                q.append(i)
                safeNodes[i] = True
                visited.add(i)

        res = []
        while q:
            node = q.popleft()
            
            for source in adjList[node]:
                outDegree[source] -= 1
                if outDegree[source] == 0:
                    q.append(source)
                    safeNodes[source] = True
                    visited.add(source)

        res = []
        for i in range(n):
            if safeNodes[i]:
                res.append(i)

        return res
        
        
        
        
        
        
        
        
        
        
        
        
        # n = len(graph)
        # # States:
        # # 0 - not visited
        # # 1 - on current path
        # # 2 - unsafe
        # # 3 - safe
        # states = [0] * n

        # def dfs(node):
        #     if states[node] == 1 or states[node] == 2:
        #         return False
        #     elif states[node] == 3:
        #         return True
            
        #     states[node] = 1
        #     for neighbor in graph[node]:
        #         if not dfs(neighbor):
        #             states[node] = 2
        #             return False

        #     states[node] = 3
        #     return True

        # for i in range(n):
        #     dfs(i)

        # res = []
        # for i in range(n):
        #     if states[i] == 3:
        #         res.append(i)

        # return res
