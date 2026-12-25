class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = set()
        nums.sort()
        for i in range(len(nums)-2):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                suma = nums[i] + nums[j] + nums[k]
                if suma > 0:
                    k -= 1
                elif suma < 0:
                    j += 1
                else:
                    results.add((nums[i], nums[j], nums[k]))
                    k -=1
                    j += 1
        return [list(triple) for triple in results]