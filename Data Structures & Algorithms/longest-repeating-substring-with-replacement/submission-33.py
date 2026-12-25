class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) <= 1:
            return len(s)
        curMax = 0
        l = 0
        counter = [0] * 26
        for r in range(len(s)):
            counter[ord(s[r]) - ord("A")] += 1
            while (r - l) + 1 - max(counter) > k:
                counter[ord(s[l]) - ord("A")] -= 1
                l += 1
            curMax = max(curMax, r-l+1)
        return curMax    
        