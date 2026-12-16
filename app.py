
import streamlit as st
import pandas as pd
import folium
import streamlit.components.v1 as components
from rdflib import Graph

st.set_page_config(
    page_title="東京都文化財LODマップ",
    page_icon="🏛️",
    layout="wide"
)

st.title("東京都文化財LODマップ")
st.write("東京都の文化財245件を探すLODマップです。")

# 東京都の公開CSVを読み込む
url = "https://www.opendata.metro.tokyo.lg.jp/suisyoudataset/130001_cultural_property.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(url, encoding="cp932")
    df = df.dropna(how="all").copy()

    df["緯度"] = pd.to_numeric(df["緯度"], errors="coerce")

    df["経度"] = (
        df["経度"]
        .astype("string")
        .str.strip()
        .str.replace(r"^,\s*", "", regex=True)
    )
    df["経度"] = pd.to_numeric(df["経度"], errors="coerce")

    return df

df = load_data()

st.success("東京都の文化財データを読み込みました！")
st.write("文化財の登録件数：", len(df))
st.caption("※ NOは東京都の元データに付与された識別番号です。欠番があるため、登録件数とは一致しません。")

# RDFデータを読み込む
@st.cache_resource
def load_rdf():
    graph = Graph()
    graph.parse("data/cultural_property.ttl", format="turtle")
    return graph

g = load_rdf()

st.subheader("LODデータの情報")

col1, col2 = st.columns(2)

with col1:
    st.metric("RDFのトリプル数", f"{len(g):,}")

with col2:
    st.metric("文化財の登録件数", f"{len(df):,}")

st.success("RDFデータを正常に読み込みました！")

# SPARQL検索を行う関数
def search_rdf(kind):
    query = f"""
    PREFIX ex: <https://example.org/tokyo-cultural-property/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX schema: <https://schema.org/>

    SELECT ?name ?address
    WHERE {{
        ?property ex:culturalPropertyType
            <https://example.org/tokyo-cultural-property/type/{kind}> .
        ?property rdfs:label ?name .
        ?property schema:address ?address .
        FILTER (LANG(?name) = "ja")
    }}
    ORDER BY ?name
    """

    results = list(g.query(query))

    result_df = pd.DataFrame(
        [
            {
                "名称（RDF）": str(row.name),
                "住所（RDF）": str(row.address)
            }
            for row in results
        ]
    )

    return result_df

# 文化財の種類で絞り込む
st.subheader("文化財を種類で探す")

types = sorted(df["種類"].dropna().unique())

selected_type = st.selectbox(
    "文化財の種類を選択してください",
    ["すべて表示"] + types
)

if selected_type == "すべて表示":
    filtered_df = df.copy()
else:
    filtered_df = df[df["種類"] == selected_type].copy()

st.write("検索結果：", len(filtered_df), "件")

# 選択した種類のSPARQL検索
st.subheader("SPARQLによるLOD検索")

if selected_type == "すべて表示":
    st.info("文化財の種類を選択すると、RDFデータをSPARQLで検索します。")
else:
    sparql_df = search_rdf(selected_type)

    st.write("SPARQL検索結果：", len(sparql_df), "件")

    st.dataframe(
        sparql_df,
        hide_index=True,
        use_container_width=True
    )

    # 選択した種類のCSVとRDFを照合
    st.subheader("CSVとRDFの照合")

    csv_count = len(filtered_df)
    rdf_count = len(sparql_df)
    difference = abs(csv_count - rdf_count)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("CSVの件数", csv_count)

    with col2:
        st.metric("RDFの件数", rdf_count)

    with col3:
        st.metric("件数の差", difference)

    if difference == 0:
        st.success("CSVとRDFの件数が一致しています！")
    else:
        st.warning("CSVとRDFの件数が一致していません。")

# 全15種類の一括照合
st.subheader("全種類のCSV・RDF一括照合")

audit_rows = []

for kind in types:
    csv_count = len(df[df["種類"] == kind])
    rdf_count = len(search_rdf(kind))
    difference = abs(csv_count - rdf_count)

    audit_rows.append({
        "文化財の種類": kind,
        "CSV": csv_count,
        "RDF": rdf_count,
        "件数の差": difference,
        "判定": "一致" if difference == 0 else "不一致"
    })

audit_df = pd.DataFrame(audit_rows)

st.dataframe(
    audit_df,
    hide_index=True,
    use_container_width=True
)

total_csv = audit_df["CSV"].sum()
total_rdf = audit_df["RDF"].sum()
mismatch_count = (audit_df["件数の差"] != 0).sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("CSV合計", total_csv)

with col2:
    st.metric("RDF合計", total_rdf)

with col3:
    st.metric("不一致の種類数", int(mismatch_count))

if mismatch_count == 0 and total_csv == total_rdf:
    st.success("全種類の件数が一致しています！")
else:
    st.warning("件数が一致しない種類があります。")

# 地図を作成
st.subheader("文化財マップ")

map_df = filtered_df.dropna(subset=["緯度", "経度"])

m = folium.Map(
    location=[35.6895, 139.6917],
    zoom_start=9,
    tiles="OpenStreetMap"
)

for _, row in map_df.iterrows():
    popup_text = (
        f"<b>{row['名称']}</b><br>"
        f"{row['名称_英語']}<br><br>"
        f"種類：{row['種類']}<br>"
        f"住所：{row['住所']}"
    )

    folium.Marker(
        location=[row["緯度"], row["経度"]],
        popup=folium.Popup(popup_text, max_width=350),
        tooltip=str(row["名称"]),
        icon=folium.Icon(color="red", icon="info-sign")
    ).add_to(m)

components.html(
    m.get_root().render(),
    height=650,
    scrolling=True
)

st.write("地図上のマーカーをクリックすると、日本語名称・英語名称・種類・住所を確認できます。")

# 文化財データを表示
st.subheader("文化財データ")

display_columns = [
    "NO",
    "名称",
    "名称_英語",
    "種類",
    "住所"
]

st.dataframe(
    filtered_df[display_columns],
    hide_index=True,
    use_container_width=True,
    height=600
)
