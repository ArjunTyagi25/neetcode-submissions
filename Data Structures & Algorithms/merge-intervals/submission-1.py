class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x : x[0])
        res = [[intervals[0][0], intervals[0][1]]]

        for start, end in intervals[1:]:
            if start <= res[-1][1]: # If the start of current intervals is less than or equal to end of last interval, then we merge
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])

        return res
