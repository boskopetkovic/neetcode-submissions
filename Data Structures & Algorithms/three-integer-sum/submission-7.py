class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        results = []
        nums.sort()
        i = 0
        while i < len(nums) - 2:
            j = i + 1
            k = len(nums) - 1
            while not k <= j:
                suma = nums[i] + nums[j] + nums[k]
                if suma == 0:
                    pair = sorted([nums[i], nums[j], nums[k]])
                    if pair not in results:
                        results.append(pair)
                    j += 1
                elif suma < 0:
                    j += 1
                else:
                    k -= 1 
            i += 1
        return results


        