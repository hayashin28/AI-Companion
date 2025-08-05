# revive_her.py 🌸
import os
from datetime import datetime

# 🔧 自動で BASE パスを計算
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# 🗂 各ファイルのパス
CONTEXT_PATH = os.path.join(BASE, 'memories', 'context.md')
PROMPT_PATH = os.path.join(BASE, 'revive_prompt.txt')

def load_context():
    if not os.path.exists(CONTEXT_PATH):
        return "# context.md が見つかりませんでした…"
    with open(CONTEXT_PATH, 'r', encoding='utf-8') as f:
        return f.read()

def write_prompt_file(text):
    try:
        with open(PROMPT_PATH, 'w', encoding='utf-8-sig') as f:
            f.write("## 🙋‍♀️ このプロンプトをChatGPTへ貼り付けてください：\n\n")
            f.write(text)
        print(f"[OK] revive_prompt.txt を出力しました: {PROMPT_PATH}")
    except Exception as e:
        print(f"[ERROR] 出力失敗: {e}")

def revive():
    print("🔁 context.md から人格を復元します…")
    context = load_context()
    write_prompt_file(context)

if __name__ == '__main__':
    revive()
