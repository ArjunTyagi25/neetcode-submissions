"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        sorted_intervals = sorted(intervals, key = lambda x : x.start)
        res = 1
        end_times = [sorted_intervals[0].end]
        heapq.heapify(end_times)

        for interval in sorted_intervals[1:]:
            start_time = interval.start
            end_time = interval.end

            # This meeting does not conflict with the earliest finishing meeting
            if start_time >= end_times[0]:
                heapq.heappop(end_times)
                heapq.heappush(end_times, end_time)
            else:
                res += 1
                heapq.heappush(end_times, end_time)

        return res

        