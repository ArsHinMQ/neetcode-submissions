class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        heap = [(0, 0, 0)]
        visited = set()
        max_effort = 0
        while heap:
            effort, row, col = heapq.heappop(heap)
            if (row, col) in visited:
                continue
            max_effort = max(max_effort, effort)
            visited.add((row, col))
            if row == len(heights) - 1 and col == len(heights[0]) - 1:
                return max_effort
            for dr, dc in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                nr, nc = row + dr, col + dc
                if nr < 0 or nc < 0 or nr >= len(heights) or nc >= len(heights[0]):
                    continue
                elif (nr, nc) in visited:
                    continue
                ne = abs(heights[row][col] - heights[nr][nc])
                heapq.heappush(heap, (ne, nr, nc))

        