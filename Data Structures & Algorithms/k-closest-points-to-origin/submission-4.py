class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = list()
        for x,y in points:
            distance = -1 * (x**2 + y**2)
            heapq.heappush(result, (distance, x, y))
            if len(result) > k:
                heapq.heappop(result)
        res = []
        for _ in range(k):
            distance, x, y = heapq.heappop(result)
            res.append([x,y])
        return res