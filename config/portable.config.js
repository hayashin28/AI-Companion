const path = require("path");

// ルートディレクトリ
const ROOT = path.resolve(__dirname, "..");

// 機能ごとにカテゴリ分けしたパス構造
const config = {
  ROOT,

  bin: {
    python: path.join(ROOT, "PortableApps", "Python", "python.exe"),
    node: path.join(ROOT, "PortableApps", "Node.js", "node.exe"),
    // 他に必要な実行ファイルがあればここに追加
  },

  memories: {
    context: path.join(ROOT, "memories", "context.md"),
    history: path.join(ROOT, "memories", "history.jsonl"),
    depsMap: path.join(ROOT, "memories", "deps_map.json"),
  },

  scripts: {
    revive: path.join(ROOT, "scripts", "nia", "revive_her.py"),
    update: path.join(ROOT, "scripts", "nia", "update_memories.py"),
    // 追加スクリプトもここに
  },

  outputs: {
    revive: path.join(ROOT, "revive_prompt.txt"),
    // 他の出力ファイルもここに
  },
};

// 利便性のため flat な全パス一覧も自動生成
const flatPaths = Object.entries(config)
  .filter(([key]) => typeof config[key] === "object" && key !== "ROOT")
  .flatMap(([section, items]) =>
    Object.entries(items).map(([name, val]) => [`${section}_${name}`.toUpperCase(), val])
  )
  .reduce((acc, [k, v]) => ((acc[k] = v), acc), { ROOT });

// エクスポート
module.exports = {
  ...config,      // カテゴリ分けアクセス（例：config.memories.context）
  flat: flatPaths // 旧来型アクセス（例：flat.MEMORIES_CONTEXT）
};
