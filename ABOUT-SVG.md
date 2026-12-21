# What is SVG? / SVGってなぁに？

[← Home / 正面玄関へ](./README.md)

## 1. What is SVG? / SVGってなぁに？

SVG stands for **Scalable Vector Graphics**. It is a text-based image format that describes shapes, coordinates, curves, colors and other drawing properties.

SVG（スケーラブル・ベクター・グラフィックス）は、図形や座標、曲線、色などの描画情報を文字で記述する画像形式です。ブラウザがその情報を読み取って絵を表示します。

## 2. PNG, JPEG and SVG / PNG・JPEGとSVGの違い

![Pixel and vector comparison](./SVG-EXAMPLES.svg)

PNG and JPEG store images as pixels. When enlarged enough, their original pixel grid or blur may become visible. SVG describes vector shapes that can be redrawn at different sizes with smooth edges. Embedded raster images and some effects have limitations.

PNGやJPEGは小さな色の点（画素）の集まりです。大きく拡大すると画素やぼやけが目立つことがあります。SVGのベクター図形は拡大時に描き直されるため、輪郭を滑らかに保てます。ただし埋め込まれたラスター画像や一部の効果には限界があります。

SVG is not always smaller or faster: highly detailed artwork may require large files and considerable rendering time.

SVGが必ず軽いとは限りません。精密な作品ではファイル容量が大きくなり、表示に時間がかかることもあります。

## 3. Draw a smiley face with mathematics / 数式でニコちゃんマークを描いてみよう

The lower-left illustration above uses four mathematical shapes. Imagine drawing them on a coordinate grid.

上の図の左下は、座標平面に4つの数学的な形状を描いた例です。

| Part / 部分 | Equation / 数式 |
|---|---|
| Face / 顔 | `x² + y² = 25` |
| Left eye / 左目 | `(x + 1.8)² + (y − 1.5)² = 0.36` |
| Right eye / 右目 | `(x − 1.8)² + (y − 1.5)² = 0.36` |
| Smile / 口 | `y = 0.3x² − 2.5` (−2.5 ≤ x ≤ 2.5) |

A circle defines the face, two smaller circles define the eyes, and part of a parabola forms the smile. No need to solve the equations to enjoy the picture!

大きな円が顔、小さな円が両目、放物線の一部が口になります。数式を解けなくても、絵として楽しめます！

## 4. Add color and light / 数学的な形状に色や光を加えてみよう

The lower-right illustration uses the same geometry with fills, thicker strokes and a gradient. SVG does not directly evaluate the equations above; we convert them into drawing commands such as circles and paths. The vertical axis is reversed when converting ordinary mathematical coordinates to SVG coordinates.

右下の図は同じ形状に色、線の太さ、グラデーションを加えたものです。SVGは上の数式を直接計算するのではなく、円やパスなどの描画命令に変換して表現します。通常の数学座標からSVG座標に変換する際には縦軸の向きも反転します。

[View the SVG source / 図解のSVG原本を見る](./SVG-EXAMPLES.svg)

## 5. From simple shapes to complex art / 単純な図形から複雑な芸術作品へ

![Noel](./01-christmas/Noel.svg)

The same basic idea—describing shapes, colors and their relationships—can be extended to elaborate artwork. Curves, layers, gradients and many drawing elements can create depth and texture.

図形、色、その位置関係を記述するという基本原理を発展させると、複雑な芸術作品にもつながります。曲線や重なり、色の階調、多数の描画要素によって奥行きや質感を表現できます。

[Explore Noel / Noelの展示室へ](./01-christmas/)

## 6. SVG and Python / SVGとPythonの関係

Python is a programming language. It can calculate coordinates and generate SVG drawing commands automatically. For example, a program can create thousands of stars with different positions, sizes and colors. Python is useful but not required to create SVG.

Python（パイソン）はプログラミング言語です。座標を計算し、SVGの描画命令を自動生成できます。例えば位置、大きさ、色の異なる数千個の星を作ることもできます。SVGを作るためにPythonが必須というわけではありません。

```python
for x in range(10, 100, 20):
    print(f'<circle cx="{x}" cy="20" r="5" fill="gold"/>')
```

This example outputs five SVG circle elements, not a complete SVG file.

この例は5個の円の描画命令を出力します（これだけでは完全なSVGファイルではありません）。

## 7. How SVG Renaissance creates art / SVG Renaissanceの制作手法

1. Human curator defines the artistic brief. / 館長が制作のお題を考える。
2. AI designs the geometry and writes code. / AIが形状を設計し、プログラムを書く。
3. Python generates SVG data. / PythonがSVGデータを生成する。
4. A browser or renderer displays the artwork. / ブラウザなどが作品を表示する。
5. The curator reviews and publishes the work. / 館長が作品を鑑賞・評価し、公開する。

This project uses AI to write code rather than using image-generation AI to produce the artwork. The original SVG, source code and creative brief are shared where available. The examples on this page explain the general method, not a verified inventory of Noel's internal algorithms.

本企画では画像生成AIで絵を生成するのではなく、AIにプログラムを書かせて作品を制作します。公開可能なSVG原本、制作プログラム、お題を共有します。このページの例は一般的な制作原理の説明であり、Noelの内部アルゴリズムを個別に解析した結果ではありません。

[Creation environment and team / 制作環境・制作チーム](./TEAM.md)

---
**SVG Renaissance — Let's enjoy SVG!**
