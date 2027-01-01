class DSU:
    def __init__(self, n):
        self.n = n
        self.parent = [i for i in range(n)]
        self.size = [1] * self.n

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
        
    def union(self, a, b):
        par_a, par_b = self.find(a), self.find(b)

        if par_a == par_b:
            return False

        if self.size[par_a] <= self.size[par_b]:
            self.parent[par_a] = par_b
            self.size[par_a] += self.size[par_b]
        else:
            self.parent[par_b] = par_a
            self.size[par_b] += self.size[par_a]

        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        UF = DSU(n)

        for a,b in edges:
            if not UF.union(a-1,b-1):
                return [a,b]
        