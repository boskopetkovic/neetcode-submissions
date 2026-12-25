class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return [0]
        suma = 1
        zero = 0
        for num in nums:
            if num == 0:
                zero += 1
                continue
            suma *= num
        if zero > 0:
            results = [0] * len(nums)
            if zero == 1:
                for i, num in enumerate(nums):
                    if num == 0:
                        results[i] = suma
        else:
            results = []
            for num in nums:
                res = suma // num
                results.append(res)
        return results