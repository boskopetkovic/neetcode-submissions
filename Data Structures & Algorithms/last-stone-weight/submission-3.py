class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = - stones[i]
        heapq.heapify(stones)
        while len(stones) >= 2:
            stone1 = abs(heapq.heappop(stones))
            stone2 = abs(heapq.heappop(stones))
            if stone1 == stone2:
                continue
            dif = -1 * abs(stone1 - stone2)
            heapq.heappush(stones, dif)

        return 0 if len(stones) == 0 else abs(stones[0])