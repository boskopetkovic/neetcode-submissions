class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums:
            return None
        left = 0
        right = len(nums) - 1
        curMin = float('inf')
        while left <= right:
            if nums[left] < nums[right]:
                curMin = min(curMin, nums[left])
                break
            middle = left + ((right - left) // 2)
            curMin = min(curMin, nums[middle])
            if nums[left] <= nums[middle]:
                left = middle + 1
            else:
                right = middle - 1
        return curMin
            