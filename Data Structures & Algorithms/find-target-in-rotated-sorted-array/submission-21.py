class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        left = 0
        right = len(nums) - 1
        while left <= right:
            middle = left + ((right - left) // 2)
            if nums[middle] == target:
                return middle
            
            if nums[left] <= nums[middle]: #LEFT
                if target > nums[middle] or target < nums[left]:
                    left = middle + 1
                else:
                    right = middle - 1
            
            else:
                if target < nums[middle] or target > nums[right]:
                    right = middle - 1
                else:
                    left = left + 1
        return -1