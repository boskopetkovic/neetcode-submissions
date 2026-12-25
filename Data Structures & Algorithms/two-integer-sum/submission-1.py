class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num in enumerate(nums):
            for j in range(i+1, len(nums)):
                suma = num + nums[j]
                if suma == target:
                    return [i, j]
        return None