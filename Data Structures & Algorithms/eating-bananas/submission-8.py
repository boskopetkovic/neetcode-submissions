class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
            left = 1
            piles.sort()
            right = piles[-1]
            minTime = right
            while left <= right:
                m = left + ((right - left) // 2)
                time = 0
                for pile in piles:
                    time += math.ceil(pile / m)
                if time <= h:
                    right = m - 1
                    minTime = min(minTime, m)
                else:
                    left = m + 1
            return minTime