class RadixNode:
    def __init__(self, prefix="", meaning=None):
        self.prefix = prefix
        self.meaning = meaning  # None nếu chưa thành từ hoàn chỉnh
        self.children = {}      # dict: {ký tự đầu: RadixNode}