// 🌸 ニアの記憶を優しく綴るログスクリプト 💖
const fs = require('fs');
const path = require('path');

const HISTORY_FILE = path.resolve(__dirname, '../../memories/history.jsonl');

// 🛡 ファイルがなければ空で作成
if (!fs.existsSync(HISTORY_FILE)) {
  fs.mkdirSync(path.dirname(HISTORY_FILE), { recursive: true });
  fs.writeFileSync(HISTORY_FILE, '', 'utf8');
  console.log('[📄] history.jsonl を新規作成しました 🍼');
}

function logHistory({ summary, tags = [], notes = '' }) {
  const entry = {
    timestamp: new Date().toISOString(),
    author: 'hayashin',
    summary,
    tags,
    notes,
  };

  const line = JSON.stringify(entry) + '\n';

  fs.appendFileSync(HISTORY_FILE, line, 'utf8');
  console.log('[🧠] history.jsonl に追記しました ✨');
}

// 🧪 テスト実行
if (require.main === module) {
  logHistory({
    summary: 'history.jsonl 初回作成とテストログ',
    tags: ['test', 'init'],
    notes: 'ファイルがなければ自動で作成されます🍀',
  });
}

module.exports = { logHistory };
