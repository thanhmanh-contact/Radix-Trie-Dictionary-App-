from core.radix_node import RadixNode

class RadixTrie:
    def __init__(self):
        self.root = RadixNode()

    def _get_lcp(self, s1, s2):
        i = 0
        while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
            i += 1
        return i

    def insert(self, word, meaning):
        curr = self.root
        i = 0
        while i < len(word):
            char = word[i]
            if char not in curr.children:
                curr.children[char] = RadixNode(word[i:], meaning)
                return
            
            child = curr.children[char]
            lcp_len = self._get_lcp(word[i:], child.prefix)

            # Split node nếu chỉ trùng 1 phần
            if lcp_len < len(child.prefix):
                split_node = RadixNode(child.prefix[lcp_len:], child.meaning)
                split_node.children = child.children
                
                child.prefix = child.prefix[:lcp_len]
                child.meaning = None
                child.children = {split_node.prefix[0]: split_node}

            i += lcp_len
            if i == len(word):
                child.meaning = meaning
                return
            curr = child

    def search_exact(self, word):
        curr = self.root
        i = 0
        while i < len(word):
            char = word[i]
            if char not in curr.children: return None
            child = curr.children[char]
            if word[i:].startswith(child.prefix):
                i += len(child.prefix)
                curr = child
            else: return None
        return curr.meaning

    # --- LOGIC AUTOCOMPLETE BẰNG DFS ---
    def get_suggestions(self, prefix):
        curr = self.root
        i = 0
        current_path = ""
        
        # 1. Đi dọc theo prefix trước
        while i < len(prefix):
            char = prefix[i]
            if char not in curr.children: return []
            
            child = curr.children[char]
            lcp_len = self._get_lcp(prefix[i:], child.prefix)
            
            if lcp_len == len(prefix[i:]): 
                # Prefix của user nằm trọn trong node này
                current_path += child.prefix
                curr = child
                break
            elif lcp_len == len(child.prefix):
                # Khớp hết node hiện tại, đi tiếp xuống dưới
                current_path += child.prefix
                i += lcp_len
                curr = child
            else:
                return [] # Lệch hoàn toàn

        # 2. Bắt đầu DFS từ node cuối cùng tìm được
        return self._dfs(curr, current_path[:len(current_path) - len(curr.prefix)] + curr.prefix)

    def _dfs(self, node, path):
        res = []
        if node.meaning:
            res.append({"word": path, "meaning": node.meaning})
        for child in node.children.values():
            res.extend(self._dfs(child, path + child.prefix))
        return res

    def display(self, node=None, indent=""):
        if node is None: node = self.root
        status = f" -> ({node.meaning})" if node.meaning else ""
        print(f"ROOT" if node == self.root else f"{indent}└── {node.prefix}{status}")
        for char in sorted(node.children.keys()):
            self.display(node.children[char], indent + "    ")

    def delete(self, word):
        def _delete(node, current_word):
            # 1. Tìm node: Đã đi hết từ cần xóa
            if not current_word:
                if node.meaning is None:
                    return False  # Từ không tồn tại
                
                # 2. Xóa meaning
                node.meaning = None
                
                # Trả về True nếu node này KHÔNG CÓ CON (để node cha xóa nó đi)
                return len(node.children) == 0

            # Tìm đường đi tiếp
            char = current_word[0]
            if char not in node.children:
                return False  # Không tìm thấy
            
            child = node.children[char]
            if not current_word.startswith(child.prefix):
                return False  # Không khớp prefix
            
            # Đệ quy đi xuống
            should_delete_child = _delete(child, current_word[len(child.prefix):])
            
            # --- XỬ LÝ LÚC QUAY LUI (BACKTRACK) ---
            if should_delete_child:
                # 3a. Nếu con báo là nó không có con -> Xóa con luôn
                del node.children[char]

            # 3b. Có 1 con -> MERGE NODE
            # Điều kiện: node hiện tại chỉ có đúng 1 con, không có meaning và không phải root
            if len(node.children) == 1 and node.meaning is None and node != self.root:
                only_char = list(node.children.keys())[0]
                only_child = node.children[only_char]
                
                # Gộp tiền tố (prefix)
                node.prefix += only_child.prefix
                node.meaning = only_child.meaning
                # Trỏ thẳng xuống các con của node con
                node.children = only_child.children
                
            # 3c. Nhiều con (len > 1) -> Tự động giữ lại (vì code nhảy qua lệnh if bên trên)
            
            # Báo cho node cha biết node hiện tại có cần bị xóa không (nếu thành node rỗng)
            return len(node.children) == 0 and node.meaning is None

        _delete(self.root, word)