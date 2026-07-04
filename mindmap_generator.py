import json

class MindMap:
    def __init__(self, title="My Mind Map"):
        self.title = title
        self.nodes = {} # Root nodes

    def add_node_robust(self, path, content):
        """
        Adds a node with content. If a node at the given path already exists and has subnodes,
        this content will be stored under a special key '_content' for that node.
        If it's a new leaf node, the content is the value.
        """
        current_level = self.nodes
        for i, topic in enumerate(path):
            if topic not in current_level:
                current_level[topic] = {"_children": {}} # Initialize with children dict
            
            # If current_level[topic] is already content (string), convert it to a dict with _content
            if not isinstance(current_level[topic], dict):
                current_level[topic] = {"_content": current_level[topic], "_children": {}}
            elif "_children" not in current_level[topic]:
                current_level[topic]["_children"] = {} # Ensure _children exists

            if i == len(path) - 1: # Last element in path
                current_level[topic]["_content"] = content
            else:
                current_level = current_level[topic]["_children"]


    def display(self, node_map=None, indent=0):
        if node_map is None:
            print(f"\n--- {self.title} ---")
            node_map = self.nodes
        
        for key, value in node_map.items():
            prefix = "  " * indent
            if isinstance(value, dict):
                content = value.get("_content", "")
                print(f"{prefix}- {key}{f': {content}' if content else ''}")
                if value["_children"]:
                    self.display(value["_children"], indent + 1)
            else: # It's a string content (simple leaf node, should not happen with robust add_node)
                print(f"{prefix}- {key}: {value}")

def get_path_input():
    while True:
        path_str = input("Nhập đường dẫn chủ đề (ví dụ: 'Chủ đề chính > Chủ đề con > Chi tiết'): ")
        if not path_str.strip():
            print("Đường dẫn không được để trống. Vui lòng thử lại.")
            continue
        return [p.strip() for p in path_str.split('>') if p.strip()]

def main():
    mindmap = MindMap("Mind Map Kiến Thức Của Tôi")

    while True:
        print("\n--- MENU ---")
        print("1. Thêm chủ đề/chi tiết")
        print("2. Hiển thị Mind Map")
        print("3. Thoát")
        choice = input("Chọn chức năng: ")

        if choice == '1':
            path = get_path_input()
            if not path:
                print("Đường dẫn không hợp lệ. Vui lòng thử lại.")
                continue
            content = input("Nhập nội dung/mô tả cho chủ đề này (để trống nếu chỉ là tiêu đề): ")
            # If no explicit content, use the last topic name as content
            mindmap.add_node_robust(path, content if content else path[-1]) 
            print("Đã thêm chủ đề/chi tiết.")
        elif choice == '2':
            mindmap.display()
        elif choice == '3':
            print("Kết thúc chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

if __name__ == "__main__":
    main()
