# 参照資料と利用条件

SVG RENAISSANCE　｜　祝福の地球 ―― A Celebration of Earth

## 地理情報

**Made with Natural Earth.**　[配布元](https://www.naturalearthdata.com/) ／ [利用条件](https://www.naturalearthdata.com/about/terms-of-use/)

Natural Earth がパブリックドメインとして公開する次のベクターデータを使用しました。配布元は、加工・再配布や商用利用を認め、クレジットを任意としています。ここでは由来をたどれるよう明記します。

| データ | 版 | 用途 |
|---|---|---|
| [Land 1:50m](https://naturalearth.s3.amazonaws.com/50m_physical/ne_50m_land.zip) | 4.1.0 | 陸地と島の輪郭 |
| [Lakes 1:50m](https://naturalearth.s3.amazonaws.com/50m_physical/ne_50m_lakes.zip) | 5.0.0 | 湖の輪郭 |
| [Populated Places Simple 1:10m](https://naturalearth.s3.amazonaws.com/10m_cultural/ne_10m_populated_places_simple.zip) | 5.1.2 | 都市の経緯度と人口属性 |

`extract.py` が求めるのは、上記3つのZIPを展開したシェープファイル一式です。再抽出する場合のみプロジェクト直下の `geo/` にまとめて置き、`python3 extract.py` を実行します。配布元のファイルが更新される可能性があるため、同じ作品の再現には同梱の `data/Earth.json` をお使いください。

経緯度を小数点以下4桁に丸めて、陸地1,422輪郭、湖465輪郭、人口属性 `pop_max` が4,000を超える都市6,565地点を格納しました。数は投影前のデータ全体です。発光の位置・強さには夜側の判定、遠近、乱数による調整が入ります。雲、星空、地表の起伏、明暗境界、光の強さは作品用の表現です。衛星写真、夜間光の観測画像、国境線は使っていません。

## 書体

すべて [SIL Open Font License 1.1](https://openfontlicense.org/) で配布されている書体です。使用したファイルの内部情報とライセンスを照合しました。下表のフォルダーにはフォントと著作権表示を含む `OFL.txt` を同梱しました。フォントを再配布する場合は、それぞれの表示とライセンスを保持してください。

| 用途 | 書体・プロジェクト | 権利表示とバージョン | 同梱場所 |
|---|---|---|---|
| 年号・動画の英語作品名 | [Bodoni Moda](https://github.com/indestructible-type/Bodoni) Regular | © 2020 The Bodoni Moda Project Authors、2.005 | data/bodoni/ |
| 二つのメッセージ・動画の英字 | [Jost](https://github.com/indestructible-type/Jost) Regular | © 2020 The Jost Project Authors、3.710 | data/jost/ |
| 動画のコード・行番号 | [DM Mono](https://github.com/googlefonts/dm-mono) Regular | © 2020 The DM Mono Project Authors、1.000 | data/dm/ |
| 動画の日本語 | [Noto Sans CJK JP](https://github.com/notofonts/noto-cjk) Regular | © 2014–2021 Adobe、2.004 | data/noto/ |

Noto Sans CJK JP は動画の文字に合わせて字形を抜き出し、配布用の内部名を CelebrationJP に変更したサブセットです。日本語を追加して動画を編集する場合は、必要な字形を備えた書体を指定してください。完成SVGの文字は字形の輪郭から作ったパスです。フォントファイルをSVG内部に含めていません。

## 作品とツールの範囲

花火の軌道、背景、彩色、文字の組み方、動画のレイアウトは本作のために作成しました。上記の地理資料とフォントの利用条件は、それぞれの素材に適用されます。作品全体やオリジナルのソースコードについて、この文書で新たな公開ライセンスは設定していません。

Pythonの依存パッケージは `requirements.txt` に記載しました。SVGのPNG変換には [resvg-py](https://pypi.org/project/resvg-py/)、映像の符号化には [FFmpeg](https://ffmpeg.org/) と [x264](https://www.videolan.org/developers/x264.html) を使いました。実行環境やツールのバイナリは配布物に含めていません。音声・楽曲・外部映像は使用していません。
