class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = { i : [] for i in range(1,n+1) }
        for src, des, time in times:
            adjList[src].append((des, time))

        minHeap = [(0,k)]
        heapq.heapify(minHeap)
        visited = set()

        while minHeap:
            currTime, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)

            if len(visited) == n:
                return currTime

            for nextNode, time in adjList[node]:
                if nextNode not in visited:
                    heapq.heappush(minHeap, (currTime + time, nextNode))

        return -1
        
        