class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sortedNums = sorted(nums)
        maximum = 1
        cur = 1
        i = 0
        while i < (len(sortedNums)-1):
            while i < (len(sortedNums)-1) and (sortedNums[i]+1) >= sortedNums[i+1]:
                if sortedNums[i]+1 == sortedNums[i+1]:
                    cur +=1
                i += 1
            i += 1
            maximum = max(maximum, cur)
            cur = 1
        return maximum