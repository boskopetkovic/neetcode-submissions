class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if len(heights) < 2:
            return 0
        front = 0
        back = len(heights) - 1
        curMax = 0
        while front < back:
            height = min(heights[front], heights[back])
            volume = height * (back - front)
            curMax = max(curMax, volume)
            if heights[front] > heights[back]:
                back -= 1
            else:
                front += 1
        return curMax
        