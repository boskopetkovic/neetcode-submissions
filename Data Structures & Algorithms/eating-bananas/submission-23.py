class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        curBest = right
        while left <= right:
            middle = left + ((right - left) // 2)
            time = 0
            for pile in piles:
                time += math.ceil(pile / middle)
            if time <= h:
                right = middle - 1
                curBest = min(curBest, middle)
            else:
                left = middle + 1
        return curBest