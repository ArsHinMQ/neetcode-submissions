"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda k: k.start)
        heap = []
        rooms = 1
        for iv in intervals:
            cs, ce = iv.start, iv.end
            if heap:
                pe = heapq.heappop(heap)
                if pe > cs:
                    rooms += 1
                    heapq.heappush(heap, pe)

            heapq.heappush(heap, ce)
        return rooms