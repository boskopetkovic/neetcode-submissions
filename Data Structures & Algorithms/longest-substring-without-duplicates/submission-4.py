class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        seen = set()
        l = r = 0 
        curMax = 0
        while l < len(s) and r < len(s):
            if s[r] in seen:
                seen.remove(s[l])
                l += 1
            else:
                curMax = max(curMax, (r - l)+1)
                seen.add(s[r])
                r += 1
        return curMax