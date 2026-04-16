from fastapi import FastAPI
import json
import os

app = FastAPI()
JSON_PATH = "/home/pkpd/Desktop/Coin_GUI/cash_inventory.json"

#v讀取 JSON
@app.get("/inventory")
def get_inventory():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

# 修改 JSON (傳入新的存量數據)
@app.post("/update")
def update_inventory(data: dict):
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    return {"status": "success", "updated_data": data}
