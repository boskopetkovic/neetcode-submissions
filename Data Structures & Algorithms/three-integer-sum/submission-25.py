class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        nums.sort()
        results = set()
        for i in range(len(nums) - 2):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                suma = nums[i] + nums[j] + nums[k]
                if suma == 0:
                    results.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1
                elif suma > 0:
                    k -= 1
                else:
                    j += 1
        return [list(triple) for triple in results]