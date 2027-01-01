class WordDictionary:

    def __init__(self):
        self.trie = dict()

    def addWord(self, word: str) -> None:
        d = self.trie
        for char in word:
            if char not in d:
                d[char] = dict()
            d = d[char]
        d["$"] = True

    def search(self, word: str) -> bool:
        def dfs(node:dict, i:int) -> bool:
            if i == len(word):
                return "$" in node
            char = word[i]

            if char == ".":
                for key, child in node.items():
                    if key != "$":
                        if dfs(child, i + 1):
                            return True
                return False
            
            if char not in node:
                return False
            
            return dfs(node[char], i + 1)
        return dfs(self.trie, 0)
