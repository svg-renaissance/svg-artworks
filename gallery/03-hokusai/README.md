# SVG RENAISSANCE — 名画再構築シリーズ No.001

## 葛飾北斎《冨嶽三十六景　神奈川沖浪裏》

*The Great Wave off Kanagawa · A vector reconstruction in Python and SVG*
![The Great Wave off Kanagawa](./Kanagawa_X.png)

*SVG RENAISSANCE — Python & SVG*

大波の先からこぼれる小さな白い点と、波間に遠く見える富士。この二つの白を、紙の色と藍の重なりでどこまで残せるかを試みました。東京富士美術館が所蔵する一枚の摺りに対象を絞り、黄ばんだ紙の端、空のぼかし、線の途切れを含む配布画像の見え方を追いました。

画像生成AI、既存のSVG作品、第三者のベクター化データは使用していません。画像解析による色版の輪郭抽出と、座標を個別に指定した曲線、数式による顔料の重なり・繊維の描画を組み合わせました。完成SVGは外部ファイルやフォントに依存しません。

## 原画との比較 / Comparison

![Original and SVG Reconstruction](./Comparison.png)

左：原画（東京富士美術館蔵）  
右：SVG RENAISSANCEによる再構築

Left: Original artwork  
Right: SVG reconstruction

## 出典と利用条件

**葛飾北斎《冨嶽三十六景　神奈川沖浪裏》東京富士美術館蔵**  
東京富士美術館収蔵品データベース掲載画像。天保元〜3年（1830–32）頃、木版多色刷、横大判錦絵。作品寸法は縦24.6 × 横36.5 cm。

- [東京富士美術館 作品詳細（日本語）](https://fujibi.or.jp/collection/artwork/03628/)
- [Tokyo Fuji Art Museum Collection（指定の英語版・画像配布元）](https://fujibi.or.jp/en/collection/artwork/03628/)
- 館の表示は **CC 0 Public Domain**。原作品はパブリックドメインで、館が当該デジタル画像について有し得る権利には CC0 が示されています。確認日 2026年12月23日。
- 題名の先頭は美術館の表記に合わせて「冨」としました。依頼文は「富」のまま PROMPT.md に収録しています。
- 美術館配布の JPEG として保存されたファイルを使用しました。ファイル名は `Katsushika Hokusai ( Thirty-six Views of Mount Fuji_ The Great Wave off Kanagawa ).jpg`。画像寸法は横950 × 縦626 px、sRGB、385,114 bytes。別の摺りや Google Arts & Culture の画面画像との合成はしていません。
- ZIP の `evidence/TFAM_03628.jpg` は上記ファイルの内容を変えずに短い名前を付けた照合用資料です。`evidence/CC0.jpeg` は利用条件が写った提供スクリーンショットです。両ファイルは完成SVGから参照されません。
- CC0 の記載は館の当該画像についてのものです。この再構築は独自の研究制作で、美術館の公式複製ではありません。制作コードやスクリーンショット全体へのライセンス指定は含みません。

## ファイル案内

| ファイル | 内容 |
|---|---|
| [Kanagawa.svg](https://github.com/svg-renaissance/svg-artworks/releases/download/hokusai-v1.0/Kanagawa.svg) | ベクター原本。viewBox は 950 × 626。40.54 MB |
| [Kanagawa_7600.png](https://github.com/svg-renaissance/svg-artworks/releases/download/hokusai-v1.0/Kanagawa_7600.png) | 原本から各軸8倍で書き出した 7,600 × 5,008 px のPNG |
| [Kanagawa_X.png](./Kanagawa_X.png) | 掲載・閲覧用の 1,900 × 1,252 px のPNG。5 MB未満 |
| [Comparison.png](./Comparison.png) | 左に公式配布画像、右に再構築結果を置いた独立の比較資料 |
| [TECHNIQUE.md](TECHNIQUE.md) | 版の構成、制作手順、試作時の修正 |
| [EVALUATION.md](EVALUATION.md) | 部位別の照合、自己評価、再現の限界 |
| [PROMPT.md](PROMPT.md) | 制作指示 |
| [kanagawa.py と plates.json.gz](./Kanagawa_Source.zip) | オフラインで同じSVGを書き出すための2ファイル |
| rebuild.py、separate.py、tones.py | 参照JPEGから色版と微細な形状を測定する追加コード |
| raster.py、verify.py、inspect_print.py、compare.py | PNG書き出し、画像照合、比較資料の作成 |
| validation.json と SHA256SUMS.txt | 測定値、各ファイルの検査値 |

SVG作品原本と高解像度PNGはReleasesからダウンロードできます。

Python制作プログラムおよび再現用ファイルは、[Kanagawa_Source.zip](./Kanagawa_Source.zip) に収録されています。

スマートフォンでは、最初に[軽量PNG](./Kanagawa_X.png)を開くことをおすすめします。

## Downloads / ダウンロード

- [SVG Artwork / SVG作品原本 (38.7 MB)](https://github.com/svg-renaissance/svg-artworks/releases/download/hokusai-v1.0/Kanagawa.svg)
- [High-resolution PNG / 高解像度PNG (59.2 MB)](https://github.com/svg-renaissance/svg-artworks/releases/download/hokusai-v1.0/Kanagawa_7600.png)
- [Python Source Code / Python制作プログラム](./Kanagawa_Source.zip)
- [Release Page / リリースページ](https://github.com/svg-renaissance/svg-artworks/releases/tag/hokusai-v1.0)


## SVGの再生成

ZIPを展開し、そこを作業ディレクトリにします。Python 3.12 の標準ライブラリのみで動作確認済みです。JPEGとインターネット接続は不要です。

```sh
python3 kanagawa.py --out reproduced.svg
```

Windows では `py -3.12 kanagawa.py --out reproduced.svg` でも実行できます。コードが同じフォルダの版データを読み、空、輪郭、淡い摺り、かすれ、繊維を重ねてSVGを作ります。出力時に表示される SHA-256 を下記と照合できます。

```text
d3bffd0cf9df90e0ee171e5b86b2dc9c01e78472cb6b0feb68ae2a9a82bb49b0
```

## 測定工程も含めた再制作

以下は任意です。配布版と同じ環境は Linux、Python 3.12.16、librsvg 2.60.0、Cairo 1.18.4、GLib / GObject です。Pythonの追加パッケージは requirements.txt に記載しました。別環境では画像デコーダーや描画ライブラリによる数値差が出る場合があります。版データを再計算して置き換えるため、展開したフォルダのコピーで行うと比較しやすくなります。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python rebuild.py evidence/TFAM_03628.jpg
python kanagawa.py
python raster.py Kanagawa.svg 8 Kanagawa_7600.png
python verify.py evidence/TFAM_03628.jpg
python mobile.py
python compare.py evidence/TFAM_03628.jpg
```

最後の比較資料だけは、Linux の `/usr/share/fonts/opentype/noto/` にある Noto Sans CJK の Regular と Bold を使用します。SVG本体の文字はすべて曲線です。PNGだけが必要な場合は通常のSVG対応ソフトでも原本を開き、縦横比を固定して幅7,600 pxでページ全体を書き出せます。

## Licenses / 利用許諾

原画および参照画像の利用条件については、上記「出典と利用条件」をご確認ください。以下の利用許諾は、SVG RENAISSANCEによる再構築成果物および制作プログラムについて、当方が許諾できる権利の範囲で適用されます。

For the original artwork and reference image, please refer to the source and usage terms above. The licenses below apply to the reconstruction and source code only to the extent that SVG RENAISSANCE can grant such rights.
- [General license information / 総合利用案内](../../LICENSE.md)
- [Artwork — CC BY 4.0 / 作品](../../LICENSE-ART.md)
- [Source code — MIT License / 制作プログラム](../../LICENSE-CODE.txt)

---

[Return to the main gallery / 正面玄関へ戻る](../../README.md)

**SVG Renaissance**

Art through mathematics and programming.

**Let's enjoy SVG!**
