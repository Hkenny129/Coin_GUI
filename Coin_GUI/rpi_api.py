from flask import Flask, request, jsonify
import json
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
filename = "money_storage.json"

# 定離存放港幣相關資料的資料夾
BASE_DIR = '/home/pkpd/Desktop/Coin_GUI'
if not os.path.exists(BASE_DIR):
    os.makedirs(BASE_DIR)

def get_file_path(filename):
    # secure_filename 會過濾掉 '../' 等危險路徑符號
    safe_name = secure_filename(filename)
    if not safe_name.endswith('.json'):
        safe_name += '.json'
    return os.path.join(BASE_DIR, safe_name)

@app.route('/api/json/<filename>', methods=['GET'])
def get_json(filename):
    path = get_file_path(filename)
    if not os.path.exists(path):
        return jsonify({"error": f"檔案 {filename} 不存在"}), 404

    with open(path, 'r', encoding='utf-8') as f:
        return jsonify(json.load(f))

@app.route('/api/json/<filename>', methods=['POST'])
def update_json(filename):
    path = get_file_path(filename)
    new_data = request.get_json()

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, indent=4, ensure_ascii=False)

    return jsonify({"message": f"{filename} 已成功更新"})

if __name__ == 'main':
    app.run(host='0.0.0.0', port=5000)