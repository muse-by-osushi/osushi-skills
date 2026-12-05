# テスト

このフォルダは、スキルが [SPEC.md](../SPEC.md) の形式を守っているかを確かめるためのテストを置く場所です。

テストは2層あります。

## 第1層：静的チェック（実装済み）

依存なしの Python スクリプトが、各スキルフォルダ（`SKILL.md` を含むフォルダ）を SPEC.md と照合します。

- `SKILL.md` があること
- frontmatter があり、`name` と `description` を含み、`name` がフォルダ名と一致すること
- SPEC.md の必須セクションがあること
  - 建て付け（見出し、またはタイトル直下のリード文）
  - 手順（本文のセクション）
  - 完了条件（Done when）のチェックリスト
  - 調査の出典（プラットフォーム調査の数値を含むスキルのみ。現在は記事変換系の3スキル）
- ローカルでの実行方法：

```sh
python3 tests/static/check_skills.py
```

- スキルごとに PASS/FAIL を表示し、1件でも失敗があれば終了コードが非ゼロになります。GitHub Actions（`.github/workflows/skill-checks.yml`）が push と pull request のたびに同じチェックを回します。

## 第2層：LLM 評価（ランナー実装済み・休止中）

スキルにサンプルの入力を与え、出力が期待どおりかを LLM に判定させる層です。

> **休止中（2026-12-05）**：推論先に想定していた GitHub Models は、2026年7月30日にサービス自体が終了していました（終了後のエンドポイントは、どんなリクエストにも HTTP 200 で本文「OK」だけを返します）。ランナーの実装とケースのパース・採点の流れは動作確認済みですが、実走行できる推論先がないため休止します。再開する場合は、別の推論 API（無料枠のある他社 API 等）へ向けてエンドポイントと認証を差し替えてください。

### ランナー（`tests/eval/run_eval.py`）

依存なしの Python スクリプトで、1ケースについて次の2段階を回します。

1. **生成**：対象スキルの `SKILL.md` を指示として、ケースの Input をモデルに渡し、候補出力を作る
2. **判定**：Input・候補出力・ルーブリックをモデルに渡し、観点ごとに「満たす／満たさない」と理由を JSON で返させる

結果は観点ごとの PASS/FAIL と `SCORE: n/m` の形で表示されます。レポート専用で、観点が満たされなくても終了コードは 0 のままです（スモークテストとして扱い、最終判断は書き手が行います）。

- モデルは GitHub Models の無料枠を想定していました（休止中。上の注記を参照）。認証は `GITHUB_TOKEN` 環境変数のみで、新しい API キーは要りません。デフォルトのモデルは `openai/gpt-4o-mini`（`--model` で変更可）。
- ローカルでの確認（API を呼ばないドライラン）：

```sh
python3 tests/eval/run_eval.py --dry-run
```

- 実際の実行（`GITHUB_TOKEN` が必要）：

```sh
python3 tests/eval/run_eval.py
```

- GitHub Actions では、手動実行（workflow_dispatch）専用のワークフローで回します。同梱の [`eval/eval-workflow.yml`](eval/eval-workflow.yml) の内容を、GitHub のウェブ UI から `.github/workflows/eval.yml` として追加してください（Muse の GitHub 連携にはワークフロー権限がないため、配置だけ手動で行う形にしています）。追加後は Actions タブから `eval-smoke-test` を選んで実行します。対象ケースは実行時に入力できます。

### v1 の対応範囲

- フル実行の対象は、Input が短いケース（既定では 2,000 字まで）です。既定のケースは `de-ai-writing/case-001.md` です。
- `jp-to-ko-article` と `jp-to-vi-article` のケースは、記事全文（約6,200字）を Input に貼る形式のため、パースとドライランはできますが、生成はスキップされます（上限は `--max-input-chars` で変更できます）。長文ケースの評価は今後の課題です。

### ケースファイルの形式

ケースは `tests/<skill-name>/case-NNN.md` に置きます。各ケースは次の4要素で構成します。

1. **対象スキルとケースの狙い**：どのスキルを、何のために試すか
2. **入力（Input）**：スキルに与える原文・素材をそのまま貼る
3. **参照出力（Reference output）**：書き手が実際に採用した正解例（あれば）
4. **期待する性質とルーブリック（Expected properties / rubric）**：合否の判定に使う観点のチェックリスト。数値の保持・意味の保持など、機械的にも確認できる観点を先に書き、最後に全体の印象を置く

### 判定の考え方

- LLM 評価は合否の自動判定ではなく、PR や手動実行でのスモークテストとして扱います。スコアは目安であり、最終判断は書き手が行います。
- ルーブリックの観点ごとに「満たす／満たさない」を出し、満たさない観点は理由を添えます。
- 参照出力と一字一句同じである必要はありません。観点を満たしていれば、表現の違いは許容します。

## 既存のケース

- [de-ai-writing/case-001.md](de-ai-writing/case-001.md)：招待コード段落の推敲（実記事の before/after）
- [de-ai-writing/case-002.md](de-ai-writing/case-002.md)：英語エッセイのAIっぽさ除去（実記事のレビュー往復から再構成）
- [jp-to-ko-article/case-001.md](jp-to-ko-article/case-001.md)：ペルソナ実験2部作の韓国語版への組み直し（実記事の before/after）
- [jp-to-vi-article/case-001.md](jp-to-vi-article/case-001.md)：ペルソナ実験2部作のベトナム語版への組み直し（実記事の before/after）
