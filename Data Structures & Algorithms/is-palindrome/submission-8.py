class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True
        front = 0
        back = len(s) - 1
        while not back < front:
            if not s[front].isalnum():
                front += 1
            elif not s[back].isalnum():
                back -= 1
            else:
                if s[front].lower() != s[back].lower():
                    return False
                back -= 1
                front += 1
        return True