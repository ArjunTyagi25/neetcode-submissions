class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        maxBuildingHeight = -1
        res = deque()

        for i in range(len(heights)-1, -1, -1):
            if heights[i] > maxBuildingHeight:
                res.appendleft(i)
                maxBuildingHeight = heights[i]
        
        return list(res)