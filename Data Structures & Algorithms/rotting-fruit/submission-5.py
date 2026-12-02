class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottens = deque([])
        fresh = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    rottens.append((r, c, 0))
                    visited.add((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        max_d = 0
        while rottens:
            r, c, d = rottens.popleft()
            for dr, dc in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]):
                    continue
                elif (nr, nc) in visited:
                    continue
                elif grid[nr][nc] == 0:
                    continue
                fresh -= 1
                visited.add((nr, nc))
                rottens.append((nr, nc, d+1))
                max_d = max(max_d, d+1)
        return max_d if fresh == 0 else -1

        
        