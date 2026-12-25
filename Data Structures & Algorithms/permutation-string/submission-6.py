class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        r = len(s1)
        s1 = sorted(list(s1))
        for l in range(len(s2) - len(s1) + 1):
            word = sorted(s2[l:r])
            if word == s1:
                return True
            r += 1
        return False