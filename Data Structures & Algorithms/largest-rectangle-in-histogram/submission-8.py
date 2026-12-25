class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] #(i, h)
        maxArea = 0
        for i, h in enumerate(heights):
            new_index = i
            while stack and h < stack[-1][1]:
                index, height = stack.pop()
                new_index = index
                maxArea = max(maxArea, height *(i - index))
            stack.append((new_index, h))
        while stack:
            i, h = stack.pop()
            maxArea = max(maxArea, h * (len(heights) - i)) 
        return maxArea        