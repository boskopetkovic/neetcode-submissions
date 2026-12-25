class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        results = set()
        nums.sort()
        i = 0
        while i < len(nums) - 2:
            j = i + 1
            k = len(nums) - 1
            while not k <= j:
                suma = nums[i] + nums[j] + nums[k]
                if suma == 0:
                    results.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1
                elif suma < 0:
                    j += 1
                else:
                    k -= 1 
            i += 1
        return [list(pair) for pair in results]


        