class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = [] # (index, height)
        for i, h in enumerate(heights):
            new_index = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                new_index = index
            stack.append((new_index, h))
        while stack:
            index, height = stack.pop()
            maxArea = max(maxArea, height * (len(heights) - index))
        return maxArea