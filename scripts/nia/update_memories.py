import os
import json
from datetime import datetime

# 🏡 ルートとパス定義
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MEMORIES_DIR = os.path.join(ROOT, "memories")
CONTEXT_PATH = os.path.join(MEMORIES_DIR, "context.md")
HISTORY_PATH = os.path.join(MEMORIES_DIR, "history.jsonl")
DEPS_PATH = os.path.join(MEMORIES_DIR, "deps_map.json")

def write_deps_map():
    os.makedirs(MEMORIES_DIR, exist_ok=True)
    deps = {
        "context": "memories/context.md",
        "history": "memories/history.jsonl",
        "updated": datetime.now().isoformat()
    }
    with open(DEPS_PATH, 'w', encoding='utf-8') as f:
        json.dump(deps, f, ensure_ascii=False, indent=2)
    print(f"✅ deps_map.json を更新しました: {DEPS_PATH}")

def update_context_md():
    if not os.path.exists(CONTEXT_PATH):
        print(f"[WARN] context.md が存在しません: {CONTEXT_PATH}")
        return

    with open(CONTEXT_PATH, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    if not content:
        print("[INFO] context.md は空でした。更新をスキップします。")
        return

    timestamp = datetime.now().isoformat()
    record = {
        "timestamp": timestamp,
        "content": content
    }

    os.makedirs(MEMORIES_DIR, exist_ok=True)
    with open(HISTORY_PATH, 'a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')

    print(f"📝 記憶を追記しました: {HISTORY_PATH}")

# 🔰 メイン処理
if __name__ == "__main__":
    print("🔄 memories 更新を開始します…")
    write_deps_map()
    update_context_md()
