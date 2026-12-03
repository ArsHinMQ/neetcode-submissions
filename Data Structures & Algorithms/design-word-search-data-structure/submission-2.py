class TrieNode:
    def __init__(self):
        self.children: dict[str, TireNode] = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True
        

    def search(self, word: str) -> bool:
        def backtrack(i: int, node: TrieNode):
            if i >= len(word):
                return node.is_end

            c = word[i]

            if c != ".":
                if c not in node.children:
                    return False
                return backtrack(i+1, node.children[c])

            for oc in node.children:
                if backtrack(i+1, node.children[oc]):
                    return True
            return False
        return backtrack(0, self.root)
