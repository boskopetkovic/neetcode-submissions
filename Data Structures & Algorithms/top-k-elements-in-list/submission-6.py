class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        results = [num for num, count in Counter(nums).most_common(k)]   
        return results