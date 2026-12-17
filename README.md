# 東京都文化財LODマップ ― 245件の文化財を探そう

## 1. 作品概要

東京都が公開する文化財オープンデータを活用し、245件の文化財を地図上で閲覧・検索できるWebアプリケーションです。

公開されているCSVデータをもとにRDFデータを作成し、LOD（Linked Open Data）の考え方に基づいて文化財情報を構造化しました。

地図による視覚的な検索に加え、SPARQLによるRDFデータの検索や、元のCSVデータとRDFデータの件数照合ができます。

## 2. 公開アプリ

**東京都文化財LODマップ**

https://tokyo-cultural-property-lod.streamlit.app/

## 3. 主な機能

### ① 文化財データの検索

東京都の文化財245件を、文化財の種類によって絞り込むことができます。

### ② 文化財マップ

Foliumを利用して、文化財の所在地を地図上に表示します。

地図上のマーカーをクリックすると、日本語名称、英語名称、種類、住所を確認できます。

### ③ SPARQLによるLOD検索

RDF化した文化財データをSPARQLで検索します。

文化財の種類を選択すると、該当する文化財の名称と住所を取得して表示します。

### ④ CSVとRDFの照合

元のCSVデータとRDFデータについて、文化財の種類ごとに登録件数を比較します。

さらに、全15種類について一括照合を行い、データ変換後の件数に不一致がないか確認できます。

現在の検証結果は以下のとおりです。

| 項目 | 件数 |
|---|---:|
| CSVの文化財登録件数 | 245 |
| RDFの文化財登録件数 | 245 |
| RDFのトリプル数 | 1,992 |
| 不一致の種類数 | 0 |

## 4. 使用データ

東京都が公開する文化財オープンデータを使用しています。

- データ提供元：東京都
- データ名：東京都文化財データ
- 公開CSV（クリックするとCSVファイルがダウンロードされます）：

[東京都の公開CSV](https://www.opendata.metro.tokyo.lg.jp/suisyoudataset/130001_cultural_property.csv)

- 文字コード：CP932
- 使用件数：245件
- ライセンス：クリエイティブ・コモンズ 表示4.0国際（CC BY 4.0）

本アプリは、東京都が公開する「東京都文化財データ」を利用し、データの整理・加工、RDF化、地図表示等を行っています。

元データ：東京都「文化財一覧」

本アプリによる加工・変換は、東京都が実施したものではありません。

※データの利用にあたっては、東京都が公開する利用条件・ライセンスを確認してください。

## 5. RDFデータの構造

CSVデータをもとにRDF（Resource Description Framework）形式のデータを作成しました。

RDFデータはTurtle形式で保存しています。

主な語彙・プロパティは以下のとおりです。

| 語彙・プロパティ | 用途 |
|---|---|
| schema:Place | 文化財の所在地を表現 |
| rdfs:label | 文化財の名称 |
| schema:address | 住所 |
| geo:lat | 緯度 |
| geo:long | 経度 |
| skos:Concept | 文化財の種類などの概念 |
| ex:culturalPropertyType | 文化財の種類との関連付け |

日本語名称と英語名称をそれぞれ保持し、文化財の種類はSKOSの概念として表現しています。

※RDFの名前空間には、開発用の仮URIとして `https://example.org/tokyo-cultural-property/` を使用しています。恒久的な識別URIではありません。

## 6. 使用技術

| 技術 | 用途 |
|---|---|
| Python | アプリケーション開発 |
| Streamlit | Webアプリケーション |
| Pandas | CSVデータ処理 |
| Folium | 地図表示 |
| RDFLib | RDFデータの読み込み・SPARQL検索 |
| SPARQL | RDFデータの検索 |
| GitHub | ソースコード管理・公開 |
| Streamlit Community Cloud | Webアプリの公開 |

## 7. ローカルでの実行方法

Python環境を用意し、必要なライブラリをインストールします。

```bash
pip install -r requirements.txt
```

プロジェクトのフォルダで以下を実行します。

```bash
python -m streamlit run app.py
```

ブラウザでローカルのアプリケーションを開くことができます。

## 8. GitHubリポジトリ

https://github.com/Mitchy888/tokyo-cultural-property-lod

## 9. ディレクトリ構成

```text
tokyo-cultural-property-lod/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── data/
    └── cultural_property.ttl
```

## 10. 作品の目的

行政が公開するオープンデータを、単に一覧表示するだけでなく、RDFとして構造化し、SPARQLによって検索できるデータとして活用することを目指しました。

また、CSVとRDFの件数を照合することで、データ変換の整合性を確認できるようにしています。

東京都の文化財情報を、地図とLODの両方から利用できる形にすることを目指した作品です。