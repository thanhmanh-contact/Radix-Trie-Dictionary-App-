from core.radix_trie import RadixTrie

class DictionaryService:
    def __init__(self):
        self.trie = RadixTrie()

    def load_data(self, data_dict):
        for word, meaning in data_dict.items():
            self.trie.insert(word, meaning)

    def add_word(self, word, meaning):
        self.trie.insert(word, meaning)

    def search_word(self, word):
        return self.trie.search_exact(word)

    def autocomplete(self, prefix, limit=5):
        results = self.trie.get_suggestions(prefix)
        return results[:limit] # Giới hạn số lượng gợi ý

    def show_tree(self):
        self.trie.display()

    def delete_word(self, word):
        if self.search_word(word):
            self.trie.delete(word)
            return True
        return False