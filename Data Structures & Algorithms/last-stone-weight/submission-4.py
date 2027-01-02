class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = list()
        for stone in stones:
            heapq.heappush_max(heap, stone)
        while len(heap) >= 2:
            stone1 = heapq.heappop_max(heap)
            stone2 = heapq.heappop_max(heap)
            if stone1 == stone2:
                continue
            dif = abs(stone1 - stone2)
            heapq.heappush_max(heap, dif)

        return 0 if len(heap) == 0 else abs(heap[0])