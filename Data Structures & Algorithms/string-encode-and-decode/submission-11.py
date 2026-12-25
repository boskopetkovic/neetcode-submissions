class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "$$EMPTY$$"
        results = []
        for s in strs:
            chars = list(s)
            for i,char in enumerate(chars):
                chars[i] = chr(ord(char) + 17)
            results.append("".join(chars))
        return "$%$".join(results)

    def decode(self, s: str) -> List[str]:
        if s == "$$EMPTY$$":
            return []
        results = []
        for res in s.split("$%$"):
            chars = list(res)
            for i,char in enumerate(chars):
                chars[i] = chr(ord(char) - 17)
            results.append("".join(chars))
        return results
        
