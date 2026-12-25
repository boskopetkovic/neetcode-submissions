class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        seen = set()
        l = 0
        curMax = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            curMax = max(curMax, (r-l)+1)
            seen.add(s[r])
        return curMax