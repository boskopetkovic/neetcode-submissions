class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxi = 0
        while not left >= right:
            volume = min(heights[left], heights[right]) * (right - left)
            maxi = max(volume, maxi)
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        return maxi
        