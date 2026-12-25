class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxi = 0
        for num in numSet:
            if num-1 not in numSet:
                cur = 0
                i = num
                while i in numSet:
                    cur += 1
                    i += 1
                maxi = max(maxi, cur)
        return maxi