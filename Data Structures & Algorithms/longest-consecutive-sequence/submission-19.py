class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        maxi = 0
        for num in numsSet:
            if num-1 not in numsSet:
                cur = 0
                i = num
                while i in numsSet:
                    cur += 1
                    i += 1
                maxi = max(cur, maxi)
        return maxi