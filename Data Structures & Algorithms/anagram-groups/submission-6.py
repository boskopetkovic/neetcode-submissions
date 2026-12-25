class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]
        results = defaultdict(list)
        for s in strs:
            code = [0] * 26
            for char in s:
                code[ord(char) - ord("a")] += 1
            results["".join(str(code))].append(s)
        return list(results.values())