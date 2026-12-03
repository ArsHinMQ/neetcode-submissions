class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = [intervals[0]]
        for i in range(1, len(intervals)):
            ps, pe = result[-1]
            cs, ce = intervals[i]
            if pe >= cs:
                result[-1] = [min(ps, cs), max(pe, ce)]
            else:
                result.append([cs, ce])
        return result