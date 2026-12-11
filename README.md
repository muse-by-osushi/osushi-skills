# osushi-skills

人の暗黙知を引き出し、伝わる形に整えるスキル集です。

AIに質問されるだけで、引き継ぎメモやオンボーディング・チェックリストができる「引き出す」スキルと、日本語の記事を文化圏ごとに組み立て直したり、AIの下書きの癖を消したりする「整えて届ける」スキルを集めています。

## 使い方（クイックスタート）

各スキルは `SKILL.md` の形になっています。使いたいスキルのフォルダごと、使うツールのスキル配置先にコピーしてください。インタビュー系スキル（handover-interview、onboarding-interview）は単体でも動きますが、相方の [praise-craft](praise-craft/) も一緒に入れるとリアクションの作法が本格版になります。

- **Claude Code**：`~/.claude/skills/<スキル名>/`（プロジェクト単位なら `.claude/skills/<スキル名>/`）にフォルダを置くと、スキルとして読み込まれます
- **スキル機能のないツール（Cursor等）**：`SKILL.md` の中身をルールやプロンプトとして読み込ませれば、そのまま手順書として使えます

どのスキルも、対象のファイルや素材を渡して頼むところから始まります。詳しくは各スキルのREADMEを見てください。

## スキル一覧

| スキル | 内容 |
|---|---|
| [handover-interview](handover-interview/) | 退職・異動のとき、質問に答えるだけで引き継ぎメモができるスキル |
| [onboarding-interview](onboarding-interview/) | 既存メンバー全員へのヒアリングを統合して、受け入れチェックリストを作るスキル |
| [praise-craft](praise-craft/) | ヒアリングのリアクションの作法。褒め方のローテーション、地雷カテゴリ、締めの儀式 |

## 書くこと

| スキル | 内容 |
|---|---|
| [jp-to-en-article](jp-to-en-article/) | 日本語記事を翻訳ではなく組み立て直しで英語記事に仕上げる。タイトル先行、構成反転、分岐では書き手が選ぶ |
| [jp-to-ko-article](jp-to-ko-article/) | 日本語記事を翻訳ではなく組み立て直しで韓国語記事（Velog向け）に仕上げる。冒頭で翻訳明示、タイトルは疑問・数字型、分岐では書き手が選ぶ |
| [jp-to-vi-article](jp-to-vi-article/) | 日本語記事を翻訳ではなく組み立て直しでベトナム語記事（Viblo向け）に仕上げる。言語はベトナム語を本線に、タイトルは主題＋コロン型、狙うのは保存される実測記事 |
| [de-ai-writing](de-ai-writing/) | AIの下書きから「AIっぽさ」を消す検出と修正。癖を数えて多い順に削り、主張は書き手の側に置く。日本語と英語で癖も直し方も違うという注記つき |

## ルール集

スキルが「手順書」なら、ルールは「常時効く約束」。[rules/](rules/) に、AIへの常駐指示を1本ずつ置いています。

| ルール | 内容 |
|---|---|
| [propose-saving-corrections](rules/propose-saving-corrections.md) | AIへの指摘が的確で次の改善につながりそうなら、AI側から「ルールやメモリに残す」ことを提案させる |
| [verify-referenced-sources](rules/verify-referenced-sources.md) | 参照先の中身に触れて書くときは、推測で書かず実物を開いて確認してから書く |
| [ask-one-question-at-a-time](rules/ask-one-question-at-a-time.md) | 判断や返事を求めるときは、質問を一度に1つだけにする |
| [propose-skill-extraction](rules/propose-skill-extraction.md) | 長期メモリに手順として切り出せる知見が溜まったら、AI側からスキルへの移行を提案させる |

## 共通仕様と実績

全スキル共通の形式は [SPEC.md](SPEC.md) に、実際に使った記録は [USAGE.md](USAGE.md) に置いています。

## 経緯

handover-interview は[単独リポジトリ](https://github.com/muse-by-osushi/handover-interview)で公開し、海外のスキルマーケットプレイス Agensi にも掲載されました。このリポジトリは、関連スキルをフォルダで集めた「スキル集」版です。

## フィードバック

使ってみた感想や「ここがうまくいかなかった」、改善案は歓迎します。[Issues](https://github.com/muse-by-osushi/osushi-skills/issues) でお気軽にどうぞ。

## ライセンス

MIT（各フォルダのLICENSEを参照）
