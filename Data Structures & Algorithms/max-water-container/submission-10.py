class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if len(heights) < 2:
            return 0
        curMax = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            h = min(heights[r], heights[l])
            volume = h * (r - l)
            curMax = max(curMax, volume)
            if heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
        return curMax