日本語 | [English](README.en.md)

# handover-interview

退職・異動の「引き継ぎメモ」を、AIの質問責めで作るスキル（Claude Code等のAgent Skills形式）。

An Agent Skill that builds a job handover memo by interviewing you — you answer, the AI writes.

## なぜ作ったか / Why

引き継ぎが失敗するのは、能力の問題ではありません。

- 辞める側は、自分が何を知っているかを列挙できない（暗黙知だから）
- 残る側は、何が必要になるか障害が起きるまで分からない
- 結果、資料は構成図と手順書ばかりになり、「困ったときの判断」が抜ける

だから「書く」作業をやめて、「答える」作業に変えます。AIは疲れずに質問でき、「夜中に落ちたらどうするか」というシナリオ形式の質問で暗黙知を引き出せます。

Handover fails because tacit knowledge cannot be listed by its owner, and successors cannot know what they will need until something breaks. This skill replaces writing with answering: the AI interviews the leaver, including incident scenarios, and compiles the memo.

## 使い方 / Install & use

1. このリポジトリの `SKILL.md` を、スキル置き場の `handover-interview` フォルダにコピーします。
   - Claude Codeの場合：`~/.claude/skills/handover-interview/SKILL.md`
   - 任意の相方として [`praise-craft`](../praise-craft/) も一緒に入れると、インタビュー中のリアクション（褒め方のローテーション、締めの儀式）が本格版になります。入れなくても、SKILL.md内の要約版の作法で動きます。
2. AIに「引き継ぎの準備をしたい」と話しかけると、質問が始まります。
3. 質問は6ブロック（業務の棚卸し／障害シナリオ／判断の勘所／人と連絡先／権限と置き場所／受け手への警告）。最後に、受け手が困る順に並べた `handover-memo.md` が出来上がります。

## ChatGPT / Gemini / Copilot で使う場合

スキル形式に対応していないチャットAIでも使えます。[`PROMPT.md`](PROMPT.md)（英語版は [`PROMPT.en.md`](PROMPT.en.md)）の内容を全部コピーして、新しいチャットの最初のメッセージに貼るだけです。毎回貼るのが面倒なら、カスタムGPT（ChatGPT）やGem（Gemini）の指示文として登録しておくと、呼び出すだけで始まります。

なお GitHub Copilot はスキル／プラグイン形式に対応しているため、Claude Codeと同様の形で導入できます。

## 注意 / Notes

- 成果物の保存先はインタビュー開始時に決めます。下書きには連絡先や障害履歴が入るため、Git管理下のフォルダは避けるのが安全です（誤commit防止）。
- パスワード等の秘密情報そのものは質問しません（管理場所と払い出し担当まで）。
- 質問への回答に勤務先の機密が含まれる場合は、取り扱いに注意してください。完成したメモの共有範囲は本人の責任で決めてください。

## License

MIT
