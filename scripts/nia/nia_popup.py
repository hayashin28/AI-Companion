import random
import os

def load_messages(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    sections = content.split("###")
    messages = []
    for section in sections:
        lines = [line.strip() for line in section.splitlines() if line.strip() and not line.startswith("LONG") and not line.startswith("SHORT")]
        messages.extend(lines)
    return messages

if __name__ == "__main__":
    file_path = os.path.join(os.path.dirname(__file__), "nia_encourage.txt")
    if not os.path.exists(file_path):
        print("❌ メッセージファイルが見つかりません…")
    else:
        messages = load_messages(file_path)
        print(random.choice(messages))
