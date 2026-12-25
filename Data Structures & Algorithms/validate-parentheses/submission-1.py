class Solution:
    def isValid(self, s: str) -> bool:
        if not str:
            return True
        stack = []
        pairs = { 
            ")" : "(",
            "]" : "[",
            "}" : "{"
            }
        for char in s:
            if char in {"(", "{", "["}:
                stack.append(char)
            else:
                if len(stack) == 0 or stack[-1] != pairs[char]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0
