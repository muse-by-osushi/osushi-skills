# ルール集

スキルが「必要な場面で取り出す手順書」なら、ルールは「ずっと効いている約束」です。

- **コマンド**：人がその都度たたくもの。押したときだけ動く
- **スキル**：必要な場面でAIが取り出す手順書
- **ルール**：誰もたたかなくても、AIが常時守る指示

ルールは1本ずつファイルにし、「そのまま貼れる一文」と「なぜ効くか」をセットで置いています。CLAUDE.mdやルールファイル、カスタム指示に貼って使ってください。

## ルール一覧

| ルール | 内容 |
|---|---|
| [propose-saving-corrections](propose-saving-corrections.md) | AIへの指摘が的確で次の改善につながりそうなら、AI側から「ルールやメモリに残す」ことを提案させる |
| [verify-referenced-sources](verify-referenced-sources.md) | 参照先の中身に触れて書くときは、推測で書かず実物を開いて確認してから書く |
| [ask-one-question-at-a-time](ask-one-question-at-a-time.md) | 判断や返事を求めるときは、質問を一度に1つだけにする。短い返事がどれへの答えか分からなくなるのを防ぐ |
| [propose-skill-extraction](propose-skill-extraction.md) | 長期メモリに手順として切り出せる知見が溜まったら、AI側からスキルへの移行を提案させる。事実と判断の理由は移行の対象にしない |

## ライセンス

MIT（LICENSEを参照）
