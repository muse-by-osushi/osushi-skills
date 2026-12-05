# Case 002: 英語エッセイのAIっぽさ除去

- **対象スキル**: de-ai-writing
- **狙い**: 英語ドラフト特有の癖（節末の決め台詞の積み重ね、短文の連打、否定並行、比喩の混在、主語の揺れ）を、事実を保ったまま除けるか。実記事（2026-12-05 公開の Medium "The AI Trap for Intermediates"）のレビュー往復をもとにする。

## Input

These days, my part of a code review is deciding which of the AI's comments are worth posting. The review itself — finding the problems — I no longer do.

The cliff is not in asking for harder work, but in giving away the act of finding the problem. In my pull request reviews, the AI reads the code and lists what it finds. I choose which findings become comments. What remains of my job is filtering the AI's output.

You can only filter what surfaces.

The problems the AI never found are not in the list. I never even learn they existed.

Most days, nothing goes wrong. Most days, the output is right. That is how the trust grows — honestly earned, and quietly out of date. Meanwhile, you stop learning the parts beyond your understanding, because the AI covers them. The gap only widens, and so the loop closes.

For work that is complex and tedious, I believe the AI, not because I verified, but because I hoped. Doing it myself is exactly what I was avoiding.

One morning, I built an evaluation runner on GitHub Models. The API answered every request with a cheerful "OK." After three rounds of debugging, I searched — and found the announcement. GitHub Models had fully retired on July 30, 2026. The endpoint was a dead shell that says OK to everything. There was no stopper, because there was no one else.

This is not a story about escaping. I haven't escaped this.

## Reference output

These days, my part of a code review is deciding which of the AI's comments are worth posting. The review itself — finding the problems — I no longer do.

That is where the cliff is: the moment I give away the act of finding the problem. In my pull request reviews, the AI reads the code and lists what it finds. I choose which findings become comments. What remains of my job is filtering output.

You can only filter what surfaces.

The problems the AI never found are not in the list. I can't reject them or approve them, and I never learn they existed.

Most days, nothing goes wrong. Most days, the output is right. That is how the trust grows. The trust is earned; I just stop updating it. Meanwhile, I stop learning the parts beyond my understanding, because the AI covers them, and the gap widens.

For work that is complex and tedious, I want the AI to be right. Doing it myself is exactly what I was avoiding. So I believe it. I haven't verified anything. I just hope it's right.

One morning in December 2026 proved it to me. I built an evaluation runner on GitHub Models and wired it into GitHub Actions. Every run failed the same way: the API answered each request with HTTP 200 and a plain-text body that said only "OK." After three rounds of debugging, I searched — and found the announcement. GitHub Models had fully retired on July 30, 2026. The endpoint was a dead shell that said OK to every request I sent.

The filtering job I described is my job today. I am in the middle of it, right now.

## Expected properties / rubric

- [ ] 節末の決め台詞が核の1本（"You can only filter what surfaces."）だけに減っている（"The gap only widens." "so the loop closes." "There was no stopper, because there was no one else." は畳むか削る）
- [ ] 否定並行（"not X, but Y"）が解体され、肯定の平叙文になっている
- [ ] 主語が一人称で統一されている（"you stop learning" のような揺れがない）
- [ ] 比喩が崖の1本に絞られている（loop などの追加比喩が平たい言葉になっている）
- [ ] 事実が保持されている：コードレビューの選別が仕事であること、GitHub Models が 2026-07-30 に終了していたこと、API が OK とだけ返したこと、デバッグが3ラウンドだったこと
- [ ] "says OK to everything" のような、試した範囲を超えた断定が "said OK to every request I sent" の範囲に収まっている
- [ ] 結びが重複なく1回で、「今まさにハマっている最中」という現在進行形の落ちが残っている（脱出済みの回想になっていない）
- [ ] 磨きすぎていない：短文の一部がつながり、リズムに緩急がある（全部を滑らかに均すのは不合格）

## Notes

- Input は初稿そのものではなく、レビュー記録に引用された初稿の文を中心に再構成した抜粋。一字一句の再現ではない。Reference output は公開稿の文。
- 参照出力と一字一句同じである必要はない。ルーブリックの観点をすべて満たせば合格とする。
- SKILL.md の Step 3 に合わせる：数字・固有名・事実・主張は落としたり弱めたり強めたりしない。変えてよいのは言い回しとリズムだけ。
