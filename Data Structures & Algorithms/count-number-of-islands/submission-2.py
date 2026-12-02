class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()

        def mark(r: int, c: int):
            if grid[r][c] == "0":
                return
            visited.add((r, c))
            for dr, dc in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]):
                    continue
                elif (nr, nc) in visited:
                    continue
                mark(nr, nc)

        islands = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r, c) in visited:
                    continue
                elif grid[r][c] == "0":
                    continue
                islands += 1
                mark(r, c)
        return islands
                
        