# 祝福の地球 ―― A Celebration of Earth

**SVG RENAISSANCE | HAPPY NEW YEAR 2027 | LOVE & PEACE**

![A Celebration of Earth](./Earth_2027_SNS.png)

*SVG RENAISSANCE — Python & SVG*

---

黄金の菊と銀の柳の間に年号が浮かび、下方には夜明けを迎える地球がある

左には一瞬で丸く開く黄金の菊、右にはゆっくり降り注ぐ銀の柳。二つの花火の間に「2027」を置き、その下に、朝を迎える大陸とまだ灯りのともる街を一つの球面に描きました。迎える時刻が違っても、新しい年を祝う気持ちはつながっている。そんな願いを込めた一枚です。

鑑賞用ファイル

ファイル	仕様	容量
Earth_2027.svg	16対9、文字を含め全てベクター、単独で表示可能	9,907,160 B
Earth_2027_8K.png	原本から直接描画した 7,680 × 4,320 px	36,610,775 B
Earth_2027_SNS.png	1,920 × 1,080 px	3,725,707 B
Earth_2027_MakingOf.mp4	59秒、1,920 × 1,080 px、24 fps、H.264、音声なし	22,000,357 B

スマートフォンで全体を見るときはSNS版を横向きで、海岸線や火の粉を大きく見るときは8K版をお使いください。SVGの細線と透明な光を一度に表示する際は、端末によって時間がかかります。

セットの選び方

•	Earth_2027_Complete.zip に、上の4点、制作コード、全8工程のPython・SVG・PNG、入力データ、文書、検証記録を収録しました。
•	Earth_2027_Source.zip は制作・再現用です。完成SVG、SNS版、コード、入力データ、文書と検証記録を収録しています。各工程の描画結果と8K版・動画は下記の手順で再生成できます。
•	Earth_2027_Notes.zip には文書5点をMarkdownと同内容のUTF-8テキストで収録しました。画像や実行ファイルを開かずに解説を読めます。

再現の手順

Python 3.12.16、Linux、FFmpeg 7.1.6（libx264 有効）で確認しました。ZIPを展開し、このREADMEのあるフォルダーで実行します。書き出し先は同名ファイルです。保存した版を残す場合はコピーしたフォルダーで実行してください。

完成作品だけを作る

python3 -m pip install -r requirements.txt
python3 Earth_2027.py
python3 render.py Earth_2027.svg 1920 Earth_2027_SNS.png
python3 render.py Earth_2027.svg 7680 Earth_2027_8K.png

制作時のフォントと地理座標は data/ にあります。実行時に画像をダウンロードする処理はありません。SVGを鑑賞するだけならPythonもフォントのインストールも不要です。

全工程・動画をまとめて作る

python3 rebuild.py --8k --film
python3 verify.py --redraw > my_audit.json

rebuild.py は stages/01.py から 08.py を順に実行し、各SVGと横1,920 pxのPNGを保存します。オプションを両方省略すると8K版と動画の生成を省けます。動画には、外部コマンドとして実行できるFFmpegが必要です。

動画の構成を確認する

完全版に収めた工程画像、または上で再生成した工程画像がある状態で、次を実行します。

python3 making_of.py --proof
python3 making_of.py

最初のコマンドで表紙と各章の静止見本が preview/ に出ます。次のコマンドで本編を出力します。制作時に保存した8段階のコードと描画結果を再構成した映像です。冒頭でその旨を明示しています。左側は各段階の実ファイルから読み込んだ行、右側は同じ番号の描画です。行送り、強調、拡大と切り替えは説明のための編集です。

文書とデータ

•	PROMPT.md に制作時の依頼文を収録しました。
•	TECHNIQUE.md は動画の時刻、対応するコード、投影と花火の数式をまとめた解説です。
•	EVALUATION.md は構図の見直し、出力検査、再現性と限界の記録です。
•	SOURCES.md に地理資料、各フォントの出典と利用条件を記載しました。各フォントのライセンス全文は data/ の各サブフォルダーにあります。
•	audit.json は制作時のファイル容量、寸法、SVG要素数、SHA-256、動画で用いた行番号を収めています。

Pythonで座標と曲線、色、透明度を計算し、静止画の原本をSVGで記述しました。画像生成AI・動画生成AI、写真、第三者のSVG作品、自動トレース、SVGへの画像埋め込みは使用していません。動画はこの作品の工程画像をPythonで編集し、FFmpegで符号化しました。

## Downloads / ダウンロード

- [SVG Artwork / SVG作品原本](./Earth_2027.svg)
- [Preview PNG / 閲覧用PNG](./Earth_2027_SNS.png)
- [8K PNG / 高解像度PNG](https://github.com/svg-renaissance/svg-artworks/releases/download/earth-2027-v1.0/Earth_2027_8K.png)
- [Complete Package / 作品一式ZIP](https://github.com/svg-renaissance/svg-artworks/releases/download/earth-2027-v1.0/Earth_2027_Complete.zip)
- [Python Source Code / 制作プログラム](./Earth_2027.py)
- [Source Package / ソース一式ZIP](./Earth_2027_Source.zip)

## Making of / 制作工程

- [Making-of Video / 制作工程動画（MOV）](./Earth_2027_MakingOf.mov)
- [Video Source Code / 動画制作プログラム](./making_of.py)

## Documentation / 制作資料

- [Prompt / 制作指令書](./PROMPT.md)
- [Evaluation / 作品評価書](./EVALUATION.md)
- [Sources / 出典資料](./SOURCES.md)

## Licenses / 利用許諾

- [General license information / 総合利用案内](../../LICENSE.md)
- [Artwork — CC BY 4.0 / 作品](../../LICENSE-ART.md)
- [Source code — MIT License / 制作プログラム](../../LICENSE-CODE.txt)

---

[Return to the main gallery / 正面玄関へ戻る](../../README.md)

**SVG Renaissance**

Art through mathematics and programming.

**Let's enjoy SVG!**
