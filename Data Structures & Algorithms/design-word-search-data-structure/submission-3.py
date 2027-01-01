class WordDictionary:

    def __init__(self):
        self.trie = dict()
        

    def addWord(self, word: str) -> None:
        d = self.trie
        for char in word:
            if char not in d:
                d[char] = dict()
            d = d[char]
        d["$"] = "$"
        return

    def search(self, word: str) -> bool:
        q = collections.deque([(self.trie, 0)])
        while q:
            node, i = q.popleft()
            if i == len(word):
                if "$" in node:
                    return True
                continue
            
            char = word[i]
            if char == ".":
                for key, child in node.items():
                    if key != "$":
                        q.append((child, i + 1))
            elif char in node:
                q.append((node[char], i + 1))
        return False
