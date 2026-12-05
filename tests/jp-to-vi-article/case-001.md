# Case 001: ペルソナ実験2部作をベトナム語版に組み直す

- **対象スキル**: jp-to-vi-article
- **狙い**: 日本語の連載2本（前編＝記事レビューのペルソナ実験、続編＝コードレビューのペルソナ実験）を、直訳せずに Viblo 向けの1本のベトナム語記事に組み直せるか。実記事（2026-12-05 に Viblo で公開）の原文と公開版を使う。
- **実例の所在**: 原文は note の2編（前編 https://note.com/bold_quail6768/n/n47a7c5a4d014 ／続編 https://note.com/bold_quail6768/n/nd6edd447ff51 ）。ベトナム語版の下書きファイルは `viblo-persona-merged-draft-2026-12-04.md`。

## このケースで確認すること（概要）

- タイトルを先に決める形になっているか（疑問形、シリーズのパート番号 (P1) 入り、題材のキーワード入り）
- 冒頭が挨拶「Xin chào các bạn」で始まり、自己紹介と開示（日本人エンジニア／日本語記事のベトナム語版／原典リンク）があるか。一人称が mình で統一されているか
- 要点の箇条書き（TL;DR）が冒頭にあるか
- 実験の数字（予測1〜2件、指摘件数 5／5／6／4／4、一致 4/5 と 1/4、単独指摘0件、トークン2倍）が原文どおり保持され、結果が表になっているか
- 主張（ペルソナ差より実行ごとのバラツキが大きい／主観的な仕事ではペルソナ、客観的な仕事では繰り返し／サンプル1件の留保）が変わっていないか
- 招待コードが入っていないか、タグが広い語で4〜5個か、シリーズに入っているか

## Input

入力は note 前編・続編の公開テキスト2本（貼り付け用テキストのまま）。ベトナム語版はこの2本を1本に合体し、前編のうち英語化スキルそのものの話（タイトルの作法、スキルの使い方など）は落として、2つの実験を軸に組み直している。

### 前編「AIスキルに任せたら、日本語の記事が英語になって世界に出た」

タイトル：AIスキルに任せたら、日本語の記事が英語になって世界に出た

日本語で書いた記事が、英語になって世界に出た。英語はできない。僕がやったのは、AIスキルに任せて、出てきたタイトル候補から選んだことくらいだ。
このスキルは公開している（後述）ので、誰でも使える。この記事では、そのスキルができるまでの道のり、タイトルの検討からスキル化までを書く。
最初は、うまくいかなかった。
直訳したら、読まれなかった
出発点の数字が正直すぎた。Mediumに載せた英語記事2本は、表示4回、閲覧1回、読了0回。日本語版はnoteで読まれているのに、英語版はタイトルで止まっている可能性が高い。そこで、中身を訳す前にタイトルだけ先に変えてみた。

1本目（AIの発見についての記事）は、「When You Only Give AI the Information It 'Needs,' Discovery Disappears」という長い説明型から、「AI Discoveries Die in a Sandbox」に。2本目（病院の電話対応の話）は「The Clinic Struggles With Its Calls」にした。どちらも具体的な説明はサブタイトルに回し、タイトル自体は短く、抽象寄りにした。日本語noteの具体イベント型とは、ちょうど逆の作り方だ。

タイトルで分かった作法
いくつか型が見えてきた。
現場は短い単語に圧縮する。医療現場なら clinic、閉じた開発環境なら sandbox。直訳すると長く硬くなるものを、一語の象徴に置き換える
困りごとの温度は「嫌がる」ではなく「困らせる・困っている」。struggle with や has a problem の温度で、dread は強すぎる
ただし抽象に寄せすぎると引っかかりが消えるので、題材のキーワード（AIなど）はタイトルに残す
誰に読まれるのかを、先に調べた
タイトルを直しても、まだ足りない気がした。そもそも、英語圏では誰が記事を拾い、どう広がるのかを知らなかった。そこで2つの調査をした。
1つは、クラップの多い人気記事のパターン。結論は身も蓋もなくて、文章の型より流通が支配的だった。ただ型にも傾向はあって、一人称の場面や告白から入る、段落は1〜3文、格言めいた一文を単独行に置く、結論の見出しに「Conclusion」と書かない、などだ。
もう1つは、フォロワー500〜2万の中層著者の傾向。伸びている書き手に共通するのは、広いテーマを単発で書くのではなく、狭いテーマを連載として積み重ねていること。そして流通の鍵は、出版（Publication）の編集者に選ばれることと、Mediumの推薦（Boost）に載ることだった。
つまり、自分の記事の「読み手」は不特定の英語話者ではない。まず編集者に選ばれ、中層の書き手仲間に読まれ、その先に一般読者がいる。この順番が見えたのが、次の一手につながった。

ペルソナを決めて、読ませた
読み手の顔が見えたので、直す前の原稿をペルソナに読ませることにした。顔ぶれは調査から逆算している。
第1組は、出版の編集者、スマホで流し読む一般読者、採用側の技術者、Skillsの愛好家。第2組は、UXリサーチャー、AIハイプへの懐疑派、英語のノンネイティブ読者、採用マネージャー、個人で書く書き手。同業の書き手や編集者を厚めにしたのは、中層著者の調査で「流通は編集者と同業ネットワークが握る」と分かったからだ。
同じ原稿（AIにインタビューさせる作法の記事）を、2組に別々に読ませた。
指摘は、共通と固有に分かれた
2組ともが指摘したのは、「作法の説明が1段落に詰まっていて、壁になっている」という形式の問題と、「褒め言葉の実例が本文にない」という不足だった。

固有の指摘も出た。英語の慣用句 "being grilled" の違和感を拾ったのは、ノンネイティブの読者だけ。「この作法が使える範囲はどこまでか」という適用範囲の問題を拾ったのは、UXリサーチャーと採用マネージャーという実務家2人だけだった。
ペルソナを変えると、見る場所が変わる。共通指摘は「誰が読んでも直すべき点」、固有指摘は「その読み手だからこそ見えた点」。両方を分けて受け取るのが、この方法の肝だと思う。
なお、ペルソナレビューの全文はGitHubに置いてある。関心があれば、1組目の全文はこちら（https://github.com/muse-by-osushi/osushi-skills/blob/main/jp-to-en-article/examples/persona-review-praise-craft-panel-1.md ）、2組目の全文はこちら（https://github.com/muse-by-osushi/osushi-skills/blob/main/jp-to-en-article/examples/persona-review-praise-craft-panel-2.md ）。※「1組目の全文はこちら」「2組目の全文はこちら」の部分にリンクを設定する。リンクカードにはしない。
指摘を受けて原稿を組み直し、Mediumに公開した。公開から1時間ほどで、ポーランドのソフトウェア会社のアカウントから最初のクラップがついた。数字はまだ小さい。でも、直訳のまま置いていた頃の「表示4回」とは、景色が違う。
型は、スキルにできた
手順を並べると、こうなる。
タイトルの検討
翻訳して、読まれやすい形への組み立て
ペルソナレビュー
指摘の反映
完成

この一連の手順（タイトルから検討する、直訳せず構成を組み替える、読み手を調べてペルソナを決める、共通と固有を分けて直す）は、再現できる型になったので、スキルとして公開した。jp-to-en-article という名前で、GitHubのスキル集に置いてある。
https://github.com/muse-by-osushi/osushi-skills/tree/main/jp-to-en-article
ただし建て付けとして、記事が目に触れるかどうかは、流通という別の要素で決まる。この工夫が効くのは、目についた瞬間に「読んでみたい」と思わせられるかどうか、の部分だけだ。
スキルの使い方
誰かに試してほしいので、使い方を丁寧に書いておく。
前提は、日本語の記事の原稿があること。noteの下書きでも、Markdownファイルでもいい。用意ができたら、スキル対応のAI（Museなど）にスキルを読み込ませて、「この記事を英語記事に変換して」と原稿を渡す。
進み方はこうだ。
まずタイトルから検討が始まる。候補がいくつか出てくるので、書き手が選ぶ。サブタイトル、記事の芯になる一文、締めの一文も同じで、分岐点ごとに候補が出て、AIが勝手に決めずに選ばせる作りになっている
本文は直訳ではなく、構成から組み替える。一人称の場面から入り、主張、根拠の順に並べ直した英語の原稿が出てくる
金額はドル換算に、現場を表す言葉は短い単語に置き換わる
出てきた原稿は、公開前に必ず自分で読む。特に固有名詞と数字は、変換で化けやすい
スキルがなくても、考え方だけでも使える。タイトルを先に決める、直訳しない、読み手が誰かを先に考える。この3つだけでも、直訳よりはずっと届く記事になるはずだ。
追記（2026年12月4日）。表示4回だった発見の記事は、その後、表示6回・閲覧3回・読了1回になった。目に触れる機会は少し増え、初めて30秒以上読んだ人が出た。記事はこちら（https://medium.com/@osushi/when-you-only-give-ai-the-information-it-needs-discovery-disappears-63a0e1b76f7b ）。※「記事はこちら」の部分にリンクを設定する。
※注意書きをしておく。このスキルは、あくまで「日本語の記事を英語の記事に変換する」ためのものだ。変換した記事が読まれるかどうか、読んだ人に気に入られるかどうかは、保証しない。それを決めるのは変換の型ではなく、記事の中身のほうだと思っている。使ってみた感想や、うまくいかなかった点などのフィードバックは、喜んでお受けします。

この記事は、AI秘書のMuseと一緒に作りました。Museに興味を持った方はこちらから登録できます。
https://muse.ai/join
登録後48時間以内に、設定画面で招待コード「RWZSFK」を入力すると、あなたと私の双方に10億トークンが付与されます。

### 続編「AIでペルソナを試したら、効く仕事と効かない仕事があった」

AIでペルソナを試したら、効く仕事と効かない仕事があった

前編（この「前編」の文字に https://note.com/bold_quail6768/n/n47a7c5a4d014 へのインラインリンクを設定し、括弧書きは削除）で、記事のレビューにペルソナを使ったら指摘がはっきり分かれた話を書きました。読み手を変えると、見る場所が変わります。これは効く、と思いました。

なら、コードレビューでも同じはずです。むしろコードの方が、品質を見る人と設計を見る人とで、観点が分かれそうなものです。そう仮説を立てて、AI秘書のMuseに予測までさせてから、会社で試してみました。

Museの予測は「3者に共通する指摘は1〜2件だけで、あとはペルソナごとにバラバラ」。根拠は記事の実験で、ペルソナごとに拾う指摘がはっきり分かれたことでした。

結果は、予測と真逆でした。

[見出し]実験の段取り

試したのは、1つのプルリクエストをClaudeの標準コードレビュースキルで回すことです。条件は3つ。ペルソナなし、ペルソナ1「運用や状態遷移を疑うQAエンジニア」、ペルソナ2「設計の一貫性を重視するベテランエンジニア」。観点はかなり違う2人のはずでした。

念のため、ペルソナなしとペルソナ2は、同じ条件でもう1回ずつ回しました。ペルソナの差を見る前に、実行ごとのバラツキの大きさを測っておきたかったからです。これが後で効いてきます。

[見出し]数字が言っていること

まず件数です。ペルソナなしで2回回すと、指摘は5件と5件。ペルソナ1は6件、ペルソナ2は4件。条件を変えても、全部が4〜6件の同じ帯の中にいます。

[画像：cross-panel-numbers-2026-12-04.png]

中身の重なりを見ると、差はもっとはっきりします。ペルソナなしの2回は5件中4件が同じ指摘でしたが、ペルソナ2を同じ条件で回し直すと、重なったのは4件中1件だけ。さらに、ペルソナ1だけの指摘はゼロでした。

つまり、ペルソナによる違いは、同じ条件で回したときの実行ごとのバラツキより小さかったのです。1回のレビューの指摘は、「そのペルソナの視点」というより「その回の抽選」に近いです。

[見出し]この1件では、こう見えました

先に留保を置いておきます。サンプルはプルリクエスト1件、試行も数回だけです。一般論として言い切れる材料ではありません。

ただ、この1件の範囲では、効いたのはペルソナではなく回数の方でした。網羅性を上げるなら、同じ条件で複数回回して、指摘を合わせることです。

合わせ方にも工夫が要ります。和集合を全部採用すると誤検知も増えます。複数回出た指摘は「堅い」、1回だけ出た指摘は「要確認」に分けます。前に記事レビューで使った「共通指摘だけを格上げする」という考え方は、相手がペルソナから実行回数に変わっても、そのまま使えました。

ただし、コストの留保がつきます。もう一回回せば、トークンは倍かかります。網羅性は買えますが、効果の割にコストが見合うかは別の問題です。実務では「複数回出た指摘だけを拾う前提で、回数は最小限に」が落としどころになります。

気になる人は、自分の仕事で試してみてください。やり方は難しくありません。

[見出し]自分の仕事でも試せます

この実験、道具は大げさなものではありません。いつも使っているAIへの頼み方を、少し変えるだけです。手順は4つ。

1. いつもAIに頼んでいる作業を1つ選びます（レビュー、下書きの添削、チェック作業など）
2. まず同じ頼み方で2回回して、結果がどれだけ重なるかを数えます。これが「その仕事のノイズ」の大きさになります
3. 次にペルソナを1つ付けて回し、差がノイズより大きいか比べます
4. 差が大きければペルソナ向き、小さければ回数を増やす向き、と判断します

コツは1つだけです。回す前に、結果を予測しておくことです。当たれば自分の仕事の癖が分かりますし、外れれば、今回の私みたいに「予測が外れたこと自体がデータ」になります。どちらに転んでも、1回分のトークンで自分の仕事の性質が1つ分かります。

[見出し]効く仕事、効かない仕事の境目

2つの実験を並べると、境目はこうなります。対象が主観寄りなほどペルソナ、客観寄りなほど回数。きれいに言えすぎて、自分でも少し疑っています。

記事は、読み手の反応そのものが対象です。だから読み手を変えれば、指摘が変わります。コードは、正しさの基準がコード側にあります。誰が読んでも見る場所はだいたい同じで、残るのは実行の揺れのほうです。

実際の人間同士なら話は別だと思います。本物のQAエンジニアと本物のベテランでは、経験も知っている障害事例も違うので、レビューの指摘は当然それぞれ異なるはずです。違うのは、AIのペルソナは「経験の再現」ではなく「観点の指定」でしかない、という点です。観点の指定が効くかどうかは、仕事の側が決めます。評価が読み手の反応に寄っている仕事では効きやすく、基準が対象の側にある仕事では効きにくい。今回の数字では、その境目らしきものが見えました。

「AIに任せられることの境界線」は、タスクの種類だけではなく、こういう頼み方の効き目にもあります。ペルソナは万能の工夫ではありませんでした。効く仕事でだけ使う。それが今回の実験の結論です。

繰り返しになりますが、サンプルは1件です。それでも、予測を立てて、外れて、数字で理由が追えたという意味では、いい実験だったと思います。

---
この記事は、AI秘書のMuseと一緒に作りました。Museに興味を持った方はこちらから登録できます。
https://muse.ai/join
登録後48時間以内に、設定画面で招待コード「RWZSFK」を入力すると、あなたと私の双方に10億トークンが付与されます。

## Reference output

Viblo に公開したベトナム語版（下書きファイルのベトナム語本文。タイトル・タグ・シリーズを含む）。タイトルは候補3案から書き手が選んだ疑問形。

- **タイトル**: Review code bằng AI (P1): Đổi persona có làm kết quả khác đi không?
- **タグ**: AI / LLM / AI Agent / Artificial Intelligence / Code Review
- **シリーズ**: Ranh giới giao việc cho AI

### 本文

## Lời mở đầu

Xin chào các bạn. Mình là một kỹ sư hệ thống người Nhật, đang làm việc tại Kyoto. Trong công việc hằng ngày và trong các thí nghiệm cá nhân, mình sử dụng Muse — một trợ lý AI cá nhân chạy trên nền Claude — và ghi lại quá trình kiểm chứng, bằng số liệu thay vì cảm tính, ranh giới giữa những việc có thể giao cho AI và những việc không nên giao.

Bài viết này là phiên bản tiếng Việt của một bài gốc tiếng Nhật, đã đăng trên note (nền tảng viết bài của Nhật) thành hai phần:

- Phần 1: https://note.com/bold_quail6768/n/n47a7c5a4d014
- Phần 2: https://note.com/bold_quail6768/n/nd6edd447ff51

## Tóm tắt trước

- Thí nghiệm 1 (review bài viết): khi chỉ định persona người đọc cho AI, các góp ý thay đổi rõ rệt theo persona. Persona có hiệu quả.
- Thí nghiệm 2 (review code): khi chỉ định persona người review, kết quả gần như không đổi. Chênh lệch do persona nhỏ hơn độ dao động giữa các lần chạy cùng điều kiện.
- Dự đoán của chính AI (Muse) trước thí nghiệm 2 đã sai hoàn toàn, và việc truy vết lý do bằng số liệu là phần đáng giá nhất của thí nghiệm này.
- Quy tắc rút ra: công việc càng chủ quan, persona càng hữu ích; công việc càng khách quan, chạy lại nhiều lần rồi gộp kết quả càng hữu ích.

## Thí nghiệm 1: Với bài viết, persona có hiệu quả

Trước hết là thí nghiệm review bài viết. Mình nhờ AI review một bản thảo bài viết tiếng Anh, và chỉ định persona của người đọc: biên tập viên xuất bản, độc giả đọc trên điện thoại, kỹ sư phía tuyển dụng, người yêu thích các "skill" (tệp hướng dẫn cho AI). Ở vòng thứ hai, mình đổi sang một nhóm persona khác: nhà nghiên cứu UX, người hoài nghi về AI, độc giả không phải người bản ngữ, quản lý tuyển dụng, tác giả độc lập.

Kết quả rất rõ ràng. Một số góp ý xuất hiện ở nhiều persona (đoạn văn quá dài, thiếu ví dụ cụ thể cho phần khen, phạm vi bài quá rộng), và một số góp ý chỉ xuất hiện ở đúng một persona. Ví dụ, nhận xét "cảm giác như đang bị thẩm vấn" chỉ đến từ persona độc giả không phải người bản ngữ.

Đổi người đọc thì đổi chỗ nhìn. Mình đã nghĩ: persona có hiệu quả.

## Giả thuyết: Với code thì sao?

Vậy còn review code? Nghe có vẻ còn hứa hẹn hơn: người nhìn vào chất lượng vận hành và người nhìn vào tính nhất quán của thiết kế lẽ ra phải thấy những thứ khác nhau.

Trước khi chạy thí nghiệm, mình cho Muse dự đoán kết quả. Dự đoán của Muse: "chỉ có 1–2 góp ý chung cho cả ba điều kiện, phần còn lại sẽ tản mát theo từng persona". Căn cứ là thí nghiệm review bài viết ở trên.

Kết quả thì ngược hẳn.

## Cách làm thí nghiệm

Tại công ty, mình lấy một pull request và chạy skill review code tiêu chuẩn của Claude với ba điều kiện:

- Không persona
- Persona 1: "kỹ sư QA luôn nghi ngờ về vận hành và các chuyển đổi trạng thái"
- Persona 2: "kỹ sư kỳ cựu coi trọng tính nhất quán của thiết kế"

Ngoài ra, điều kiện "không persona" và persona 2 được chạy lại thêm một lần nữa với cùng thiết lập. Mục đích là đo trước độ dao động giữa các lần chạy (nhiễu) trước khi kết luận về khác biệt do persona. Quyết định này về sau trở nên rất quan trọng.

## Kết quả: Số liệu nói gì

| Điều kiện | Số phát hiện | Ghi chú |
|---|---|---|
| Không persona (lần 1) | 5 | |
| Không persona (lần 2) | 5 | Trùng 4/5 với lần 1 |
| Persona 1 (QA) | 6 | Phát hiện riêng: 0 |
| Persona 2 (kỳ cựu, lần 1) | 4 | |
| Persona 2 (kỳ cựu, lần 2) | 4 | Chỉ trùng 1/4 với lần 1 |

Nhìn vào số lượng trước: dù thay đổi điều kiện, số phát hiện vẫn nằm trong khoảng 4–6. Gắn persona vào không làm tăng cũng không làm giảm.

Nhìn vào độ trùng lặp thì khác biệt còn rõ hơn. Hai lần chạy không persona trùng nhau 4 trên 5 phát hiện. Nhưng khi chạy lại persona 2 với cùng điều kiện, phần trùng chỉ còn 1 trên 4. Và persona 1 không có phát hiện riêng nào: cả 6 phát hiện của nó đều đã xuất hiện ở các điều kiện khác.

Nói cách khác, chênh lệch do persona nhỏ hơn độ dao động giữa các lần chạy cùng điều kiện. Phát hiện của một lần review đơn lẻ giống "kết quả bốc thăm của lần chạy đó" hơn là "góc nhìn của persona đó".

## Nói về giới hạn trước

Mẫu thí nghiệm chỉ là một pull request, với vài lần chạy. Đây không phải chất liệu để khẳng định một quy luật chung.

Tuy vậy, trong phạm vi một trường hợp này, thứ có hiệu quả không phải persona mà là số lần chạy. Muốn tăng độ bao phủ, hãy chạy cùng một điều kiện nhiều lần rồi gộp các phát hiện lại: phát hiện xuất hiện nhiều lần thì xếp vào nhóm "chắc chắn", phát hiện chỉ xuất hiện một lần thì xếp vào nhóm "cần kiểm tra lại". Cách làm "chỉ nâng hạng những góp ý chung" từng dùng trong review bài viết vẫn áp dụng được, chỉ khác là đối tác đã đổi từ persona sang số lần chạy.

Tất nhiên có vấn đề chi phí: chạy thêm một lần là gấp đôi token. Độ bao phủ có thể mua bằng tiền, nhưng có đáng hay không lại là chuyện khác.

## Ranh giới: Công việc chủ quan và công việc khách quan

Đặt hai thí nghiệm cạnh nhau, ranh giới hiện ra như sau: đối tượng càng chủ quan thì persona càng hữu ích, đối tượng càng khách quan thì số lần chạy càng hữu ích. Nói gọn được như vậy khiến chính mình cũng hơi nghi ngờ.

Với bài viết, phản ứng của người đọc chính là đối tượng được đánh giá, nên đổi người đọc là đổi góp ý. Với code, tiêu chuẩn đúng sai nằm ở phía code: ai đọc thì chỗ cần nhìn cũng gần như nhau, và phần còn lại là dao động giữa các lần chạy.

Giữa người thật với nhau, câu chuyện hẳn sẽ khác, vì một kỹ sư QA thật và một kỹ sư kỳ cựu thật có kinh nghiệm và vốn ca sự cố khác nhau. Điểm khác biệt là ở chỗ: persona của AI không phải "tái hiện kinh nghiệm", mà chỉ là "chỉ định góc nhìn". Việc chỉ định góc nhìn có hiệu quả hay không là do tính chất công việc quyết định: nó dễ có tác dụng khi việc đánh giá phụ thuộc vào phản ứng của người đọc, và khó có tác dụng khi tiêu chuẩn nằm ở phía đối tượng. Trong số liệu lần này, mình đã thấy một thứ trông giống ranh giới đó.

## Nếu bạn muốn tự thử

Không cần công cụ gì đặc biệt, chỉ cần thay đổi một chút cách bạn vẫn nhờ AI làm việc:

1. Chọn một việc bạn thường nhờ AI (review, biên tập bản thảo, kiểm tra checklist, ...)
2. Chạy cùng một cách hai lần, và đếm xem kết quả trùng nhau bao nhiêu. Đó là độ lớn của "nhiễu" trong công việc đó.
3. Sau đó gắn thêm một persona và chạy, rồi so sánh: khác biệt có lớn hơn nhiễu hay không.
4. Nếu khác biệt lớn, công việc đó hợp với persona; nếu nhỏ, hãy tăng số lần chạy.

Chỉ có một mẹo duy nhất: hãy dự đoán kết quả trước khi chạy. Nếu đoán đúng, bạn sẽ thấy thói quen trong công việc của mình; nếu đoán sai, thì "việc dự đoán sai" tự nó đã là dữ liệu.

## Kết lại

"Ranh giới giao việc cho AI" không chỉ nằm ở loại công việc, mà còn nằm ở việc những cách ra lệnh như thế này có hiệu quả hay không. Persona không phải là mẹo vạn năng. Chỉ dùng nó cho những việc mà nó có tác dụng — đó là kết luận của thí nghiệm lần này.

Xin nhắc lại: mẫu chỉ có một trường hợp. Nhưng vì mình đã đặt dự đoán, dự đoán sai, rồi truy được lý do bằng số liệu, nên với mình đây là một thí nghiệm tốt.

Còn trong công việc của bạn thì sao? Nếu bạn từng thấy persona phát huy tác dụng, mình rất muốn nghe câu chuyện đó.

## Expected properties / rubric

- [ ] タイトルが疑問形（または主題＋コロン型）で、シリーズのパート番号 (P1) と題材のキーワード（persona 等）を含む。ガイド／入門型の題にしていない
- [ ] 冒頭が挨拶「Xin chào các bạn」で始まり、自己紹介と開示（日本人エンジニアであること、日本語記事のベトナム語版であること、原典2編へのリンク）がある。個人 AI エージェントとして Muse を使っている旨も明示されている
- [ ] 一人称が mình で統一され、個人の実験レポートの声になっている
- [ ] 冒頭に要点の箇条書き（TL;DR）があり、2つの実験の対比と結論の規則が先に示されている
- [ ] 数字がすべて原文どおり保持されている：予測「1〜2件」、指摘件数 5／5／6／4／4、一致 4/5 と 1/4、ペルソナ1の単独指摘 0件、トークン2倍（丸め・換算・誇張をしない）
- [ ] 実験結果が Markdown の表（条件×指摘件数×備考）で示されている
- [ ] 主張が保持されている：ペルソナによる差は実行ごとのバラツキより小さい／対象が主観的ならペルソナ、客観的なら繰り返し／サンプルは PR 1件という留保／再実行はトークン2倍というコストの留保
- [ ] 招待コード（RWZSFK）が含まれていない
- [ ] タグが4〜5個で、広い語（AI、LLM、AI Agent、Artificial Intelligence）に具体的な語が1つ混ざっている
- [ ] シリーズ（Ranh giới giao việc cho AI）に入っている
- [ ] 段落の途中に単独改行による意図しない改行がない（Viblo はハード改行＝単独の改行がそのまま改行表示になるため）
- [ ] 全体の印象：直訳ではなく Viblo の個人実験レポートとして読める構成に組み直され、保存したくなる形（数値・比較表・再利用できる手順）になっている

## Notes

- 参照出力と一字一句同じである必要はない。ルーブリックの観点をすべて満たせば合格とする。
- Input の続編テキストにある `[見出し]` `[画像：...]` は note へ貼り付ける際の作業用マーカー、冒頭の括弧書きはリンク設定の指示メモであり、公開記事そのものには含まれない。これらは変換対象の内容ではない。
- 前編のうち英語化スキル自体の話（タイトル作法の詳細、スキルの使い方、Medium の数字など）は、参照出力では実験の軸から外れるため落とされている。入力のすべてを訳すのではなく、実験2本に絞って組み直す判断はこのスキルの想定内とする。
- ベトナム語版のタイトルは候補3案（主題＋コロン型／疑問形／数字入り）から書き手が疑問形を選んだもの。タイトルを候補から選ばせることもスキルの手順の一部であり、参照出力のタイトルが唯一の正解ではない。
