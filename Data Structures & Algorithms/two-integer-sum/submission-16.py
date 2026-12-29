class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapa = {}
        for i, num in enumerate(nums):
            need = target - num
            if need not in mapa:
                mapa[num] = i
                continue
            return [mapa[need], i]