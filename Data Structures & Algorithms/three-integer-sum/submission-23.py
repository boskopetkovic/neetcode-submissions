class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        nums.sort()
        results = set()
        i = 0
        while i < len(nums)-2:
            front = i + 1
            back = len(nums) - 1
            while front < back:
                suma = nums[i] + nums[front] + nums[back]
                if suma == 0:
                    results.add((nums[i], nums[front], nums[back]))
                    front += 1
                    back -= 1
                elif suma > 0:
                    back -= 1
                else:
                    front += 1
            i += 1
        return [list(pair) for pair in results]