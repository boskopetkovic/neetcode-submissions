class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]
        results = defaultdict(list)
        for s in strs:
            code = [0] * 26
            for char in s:
                index = ord(char) - ord("a")
                code[index] += 1
            results[tuple(code)].append(s)
        return list(results.values())
