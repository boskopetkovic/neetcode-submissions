class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if len(nums) < k or k == 0:
            return []
        output = []
        l = r = 0
        arr = deque([])
        while r < len(nums):
            while arr and nums[arr[-1]] < nums[r]:
                arr.pop()
            arr.append(r)

            if l > arr[0]:
                arr.popleft()

            if r+1 >= k:
                output.append(nums[arr[0]])
                l += 1
            r += 1
        return output
