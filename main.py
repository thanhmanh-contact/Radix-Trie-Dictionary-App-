from core.dictionary_svc import DictionaryService
from utils.loader import load_json, save_json
import os

DATA_FILE = "data/dictionary.json"

def main():
    os.makedirs("data", exist_ok=True)
    
    svc = DictionaryService()
    
    # Load dữ liệu từ file
    data = load_json(DATA_FILE)
    svc.load_data(data)

    while True:
        print("\n=== ENGLISH DICTIONARY ===")
        print("1. Thêm từ")
        print("2. Tra cứu từ (Exact Search)")
        print("3. Gợi ý từ (Autocomplete)")
        print("4. Xem cấu trúc cây")
        print("5. Xóa từ")
        print("0. Thoát")
        
        choice = input("Chọn chức năng: ")

        if choice == "1":
            w = input("Nhập từ tiếng Anh: ").strip().lower()
            m = input("Nhập nghĩa: ").strip()
            svc.add_word(w, m)
            data[w] = m
            save_json(DATA_FILE, data) # Lưu lại vào file
            print(f"Đã thêm '{w}'. Cấu trúc cây thay đổi:")
            svc.show_tree()
            
        elif choice == "2":
            w = input("Nhập từ cần tra: ").strip().lower()
            res = svc.search_word(w)
            if res: print(f"Nghĩa của '{w}': {res}")
            else: print("Không tìm thấy từ này.")
            
        elif choice == "3":
            prefix = input("Nhập ký tự gợi ý: ").strip().lower()
            suggestions = svc.autocomplete(prefix)
            print(f"\nGợi ý cho '{prefix}':")
            if not suggestions:
                print("   (Không có gợi ý nào)")
            for item in suggestions:
                print(f"   - {item['word']} ({item['meaning']})")
                
        elif choice == "4":
            print("\nCẤU TRÚC RADIX TRIE HIỆN TẠI:")
            svc.show_tree()

        elif choice == "5":
            w = input("Nhập từ cần xóa: ").strip().lower()
            if svc.delete_word(w):
                # Xóa trong file JSON để đồng bộ dữ liệu
                if w in data:
                    del data[w]
                    save_json(DATA_FILE, data)
                print(f"Đã xóa '{w}' thành công. Cây đã tự động tối ưu (Merge).")
                print("Cấu trúc cây sau khi xóa:")
                svc.show_tree()
            else:
                print(f"Từ '{w}' không tồn tại trong từ điển.")
            
        elif choice == "0":
            print("Tạm biệt!")
            break

if __name__ == "__main__":
    main()