[English](README.md) | [Japanese](README-ja.md)

# my-skills

Claude Code のスキル・スラッシュコマンド・ヘルパースクリプトのコレクションです。バージョン管理で管理しています。

## 構造

```
skills/<skill-name>/SKILL.md
commands/<command-name>.md
bin/<script-name>
skills/edit-statusline/scripts/statusline-command.sh
```

## インストール

それぞれの設置先へシンボリックリンクを作成します：

```bash
# スキル
ln -s "$PWD/skills/<skill-name>" ~/.claude/skills/<skill-name>

# スラッシュコマンド
ln -s "$PWD/commands/<command-name>.md" ~/.claude/commands/<command-name>.md

# ヘルパースクリプト（$PATH の通ったディレクトリ）
ln -s "$PWD/bin/<script-name>" ~/bin/<script-name>

# statusLine コマンド
ln -s "$PWD/skills/edit-statusline/scripts/statusline-command.sh" ~/.claude/statusline-command.sh
```

## スキル一覧

| スキル | 説明 |
|--------|------|
| [compact-unfreeze](skills/compact-unfreeze/) | Remote Control ＋ `/compact` の入力フリーズバグを、バックグラウンド Monitor の発火でキューをフラッシュして回避 |
| [heart-beat](skills/heart-beat/) | `heart-beat X分` と言うと、証明完成まで自律的に作業を続ける。CronCreate のハートビートで X 分以上アイドルにしない |
| [autonomy-stat](skills/autonomy-stat/) | エージェントの1ターンあたりの自走時間をセッション JSONL から算出し、インタラクティブな HTML グラフ（モデル稼働 vs tool待ち）として描画 |
| [edit-statusline](skills/edit-statusline/) | Claude Code が今渡している statusLine のデータを、黒塗りした過去の例と比べて、表示する内容を決めてステータスラインを編集 |
| [check-usage](skills/check-usage/) | 5時間枠と週次の rate limit の状態を報告：使用率・リセット時刻・現ペースでの上限到達予測 |
| [mermaid](skills/mermaid/) | Mermaid 図のルール：ノードに背景色を使わない・ひし形を使わない・キャプションは短く |
| [manim-tts](skills/manim-tts/) | manim + VOICEVOX で音声付き解説動画を作るときの罠：キャッシュで音声が落ちる・消したはずの図形が復活する・日本語で LaTeX が落ちる |
| [my-github-md-rule](skills/my-github-md-rule/) | GitHub 上で単一言語または多言語（主言語と訳）の markdown ドキュメントを生成するルール |
| [github-math-check](skills/github-math-check/) | Markdown の数式が GitHub 側の変換を経ても壊れないか、ブラウザに渡る文字列そのものを描画して検証。数式ではない地の文の式で `*` と `_` が斜体になる箇所も探す |
| [nostr](skills/nostr/) | Nostr 作業の集約：リレー探索・NIP-19 bech32 の自前実装・CLI でのリレー調査・Web アプリの標準構成 |
| [webapp-defaults](skills/webapp-defaults/) | 素の Web ページを作るときの既定：ダークモード ON・右上ハンバーガーメニュー・UI 状態を localStorage に保存 |
| [sessiondb](skills/sessiondb/) | Claude Code セッション JSONL ログを SQLite + FTS5 で全文検索 |
| [use-bms](skills/use-bms/) | [yaBMS](https://github.com/koteitan/yaBMS) の `c/bms` CLI をビルドして使う：バシク行列の展開・比較・標準判定・ループ検出 |
| [formalization-statement-fidelity-audit](skills/formalization-statement-fidelity-audit/) | 形式化が原文どおりかを命題ごとに監査し、差異を X/Y/Z/W/S/R/U に分類して `diff/` にまとめる |
| [login-chm-again](skills/login-chm-again/) | chm（cross-host-msg）に、そのセッションが以前参加したのと同じサーバー・同じ room・同じ名前で再参加 |
| [pushover](skills/pushover/) | Pushover のスマホ通知をプロジェクト（セッションを起動したディレクトリ）ごとに on/off。on のときは human 待ち（返事が 🤖 で終わらない）で終わったターンと許可待ちのときだけ通知 |

## スラッシュコマンド一覧

| コマンド | 説明 |
|---------|------|
| [check-win-update](commands/check-win-update.md) | Windows Update の保留中更新を取得し X で不具合報告を確認 |

## bin/ スクリプト一覧

| スクリプト | 説明 |
|-----------|------|
| [claude-pushover](bin/claude-pushover) | Claude Code の会話要約を Pushover で通知（Stop フック想定） |
| [pushover](bin/pushover) | Pushover API への薄い `curl` ラッパー |
| [live-server-sil](bin/live-server-sil) | `live-server` を静かにバックグラウンド起動し、LAN の他端末からも開けるクリック可能な URL を表示 |
| [live-server-list](bin/live-server-list) | 動作中の `live-server` を PID・URL・配信ディレクトリで一覧表示 |
| [live-server-kill](bin/live-server-kill) | 動作中の `live-server` を停止（唯一のインスタンス、または port 指定） |
| [wsl-port-open](bin/wsl-port-open) | WSL のポートを LAN から到達可能にする。Windows の portproxy とファイアウォール規則を追加、UAC はポートごとに 1 回 |
| [wsl-win-ip](bin/wsl-win-ip) | Windows ホストの LAN IPv4 アドレスを表示（キャッシュ付き） |
| [sessiondb](bin/sessiondb) | Claude Code セッション JSONL ログの SQLite + FTS5 インデックス構築と検索 |
| [sessionmv](bin/sessionmv) | ディレクトリを Claude Code セッションごと移動。`--codex` で Codex の JSONL・状態メタデータにも対応 |
| [newline](bin/newline) | ファイルの改行コード（CR / LF / CRLF）を判定 |
| [nostrsocat](bin/nostrsocat) | Nostr リレー照会用の `websocat` ラッパー |
| [codexps](bin/codexps) | `codex:rescue` ジョブを一覧し、生存中のものとプロセスが消えた記録を判別 |

## statusLine

[statusline-command.sh](skills/edit-statusline/scripts/statusline-command.sh) は2行のステータスラインを描画します。
1行目は `host:dir`、2行目はコンテキストウィンドウと週次の rate limit の
ゲージ（上限到達予測つき）、モデル名、effort です。
本体は [edit-statusline](skills/edit-statusline/) スキルの中にあります。リポジトリ直下の
`statusline-command.sh` は本体へのリンクで、古いインストールのために残しています。
あわせて rate limit の読み取り値を `~/.claude/statusline-usage.log` に追記しており、
これが [check-usage](skills/check-usage/) スキルの読むデータになります。

`~/.claude/settings.json` に次のように登録します：

```json
"statusLine": {
  "type": "command",
  "command": "bash /home/<user>/.claude/statusline-command.sh"
}
```

## ライセンス

[MIT](LICENSE)
