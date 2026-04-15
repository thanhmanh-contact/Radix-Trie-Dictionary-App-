import json
import os

def load_json(filepath):
    # Kiểm tra nếu file không tồn tại HOẶC file bị trống (0 bytes)
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        return {} 
    
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # Trường hợp file có nội dung nhưng không đúng định dạng JSON
        return {}

def save_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)