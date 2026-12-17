class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        inDegree = [0] * n
        for u,v in edges:
            inDegree[v] += 1

        res = -1
        for i in range(n):
            if inDegree[i] == 0:
                if res != -1:
                    return -1
                res = i

        return res
