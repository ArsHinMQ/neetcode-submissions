class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        links = defaultdict(list)
        for u, v, t in times:
            links[u].append((v, t))

        heap = [(0, k)]
        visited = set()
        mt = 0
        while heap:
            time, node = heapq.heappop(heap)
            if node in visited:
                continue
            mt = time
            visited.add(node)
            for v, t in links[node]:
                if v in visited:
                    continue
                heapq.heappush(heap, (t+time, v))
        return mt if len(visited) == n else -1

        