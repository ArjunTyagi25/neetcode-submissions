class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x : x[1])
        res = 0
        currStartTime, currEndTime = intervals[0][0], intervals[0][1]

        for startTime, endTime in intervals[1:]:
            print(startTime, endTime)
            if startTime < currEndTime:
                res += 1
            else:
                currEndTime = endTime

        return res

# [1, 11], [2, 12], [11, 22], [1, 100]
        