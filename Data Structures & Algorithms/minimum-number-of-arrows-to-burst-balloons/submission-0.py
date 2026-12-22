class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key = lambda x : x[1])
        res = 1
        currEndPoint = points[0][1]

        for start, end in points[1:]:
            if start > currEndPoint:
                res += 1
                currEndPoint = end

        return res
        


# [[-5, 5], [-2, 1], [0, 3]] -> [-2, 1], [0, 3], [-5, 5]
