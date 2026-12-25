class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = [0] * 26
        curMax = 0
        l = 0
        for r in range(len(s)):
            counter[ord(s[r]) - ord("A")] += 1
            if s[r] != chr(counter.index(max(counter))):
                cur = (r - l) + 1 - counter[counter.index(max(counter))]
                if cur > k:
                    counter[ord(s[l]) - ord("A")] -= 1
                    l += 1
                    continue
            curMax = max((r-l) + 1, curMax)
        return curMax
                