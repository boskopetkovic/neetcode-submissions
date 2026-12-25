class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for s in strs:
            hashKey = [0] * 26
            for char in s:
                hashKey[ord(char) - ord("a")] += 1
            anagrams[tuple(hashKey)].append(s)
        return [arr for arr in anagrams.values()]