# Cheatsheet: Final Assignment Data Visualization with Python

Ringkasan pola kode, parameter penting, dan jebakan umum yang muncul pada lima notebook final assignment (wildfire Australia dan automobile sales). Seluruh contoh berasal dari notebook dan telah dirapikan agar dapat dipakai ulang.

**Versi yang diasumsikan** (diperiksa melalui `pip` pada 21 Desember 2026): Python 3.12, pandas 3.0, numpy 2.5, matplotlib 3.11, seaborn 0.13, folium 1.0, plotly 7.2, dash 4.5, dash-mantine-components 3.1. Versi pada mesin sendiri dicek dengan `pip freeze`, karena API Dash dan Mantine berbeda antar versi mayor.

---

## Daftar Isi

1. [Peta Cepat: Tugas ke Fungsi](#1-peta-cepat-tugas-ke-fungsi)
2. [Setup dan Impor](#2-setup-dan-impor)
3. [Pandas untuk Visualisasi](#3-pandas-untuk-visualisasi)
4. [Matplotlib](#4-matplotlib)
5. [Seaborn](#5-seaborn)
6. [Folium](#6-folium)
7. [Plotly Express](#7-plotly-express)
8. [Dash: Layout dan Callback](#8-dash-layout-dan-callback)
9. [Dash Mantine Components](#9-dash-mantine-components)
10. [Pola Dashboard yang Mudah Dirawat](#10-pola-dashboard-yang-mudah-dirawat)
11. [Kesalahan Umum dan Cara Memperbaiki](#11-kesalahan-umum-dan-cara-memperbaiki)
12. [Kerangka Menulis Kesimpulan](#12-kerangka-menulis-kesimpulan)
13. [Rujukan Resmi](#13-rujukan-resmi)

---

## 1. Peta Cepat: Tugas ke Fungsi

| Pertanyaan analitis | Grafik | Fungsi |
|---|---|---|
| Bagaimana tren rata-rata dari tahun ke tahun? | Line | `Series.plot(kind="line")` atau `sns.lineplot` |
| Bagaimana perbandingan nilai antar kategori? | Bar | `sns.barplot` atau `px.bar` |
| Bagaimana porsi tiap kategori terhadap total? | Pie (kategori sedikit) | `plt.pie` atau `px.pie` |
| Bagaimana sebaran satu variabel? | Histogram | `plt.hist` atau `sns.histplot` |
| Bagaimana sebaran per kelompok? | Histogram bertumpuk | `sns.histplot(hue=..., multiple="stack")` |
| Apakah dua variabel berkaitan? | Scatter atau regresi | `plt.scatter` atau `sns.regplot` |
| Variabel ketiga memengaruhi apa? | Bubble | `sns.scatterplot(size=..., hue=...)` |
| Dua skala berbeda pada satu grafik | Sumbu ganda | `ax.twinx()` |
| Dua periode berdampingan | Subplot | `fig.add_subplot(1, 2, n)` |
| Distribusi geografis berbasis titik | Peta marker | `folium.CircleMarker` |
| Distribusi geografis berbasis wilayah | Choropleth | `folium.Choropleth` |
| Eksplorasi interaktif | Dashboard | Dash dengan `Input` dan `Output` |

---

## 2. Setup dan Impor

```python
import json
import os
import urllib.request

import folium
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Pastikan folder keluaran tersedia sebelum savefig
os.makedirs("../outputs", exist_ok=True)
```

Dashboard:

```python
import plotly.express as px
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
```

Dash Mantine Components:

```python
import dash_mantine_components as dmc
from dash import Dash, _dash_renderer, dcc
from dash.exceptions import PreventUpdate

dmc.add_figure_templates()                 # mendaftarkan template mantine_light dan mantine_dark
_dash_renderer._set_react_version("19.2.4")
```

> Nilai `"19.2.4"` termasuk versi React yang tersedia pada Dash 4.5.2 (daftar: 18.2.0, 18.3.1, 19.2.4). Pada versi Dash yang lebih lama, daftar ini berbeda, sehingga nilai tersebut perlu disesuaikan.

---

## 3. Pandas untuk Visualisasi

### Membaca dan memeriksa data

```python
df = pd.read_csv(URL)

df.head()
df.shape          # (baris, kolom)
df.dtypes
df.info()         # tipe data dan jumlah non-null per kolom
df.describe()     # statistik ringkas kolom numerik
df["Region"].unique()
df.isna().sum()   # jumlah nilai kosong per kolom
```

### Mengubah tanggal dan membuat kolom waktu

```python
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month              # angka 1-12
df["Month_Name"] = df["Date"].dt.month_name()  # "January", "February", ...
```

### Agregasi

```python
# Satu kolom, satu fungsi
df.groupby("Year")["Estimated_fire_area"].mean()

# Beberapa kolom pengelompok
df.groupby(["Year", "Month"])["Estimated_fire_area"].mean()

# Beberapa metrik sekaligus dengan nama kolom hasil yang jelas
df_trends = (
    df[df["Recession"] == 0]
    .groupby("Year", as_index=False)
    .agg(
        Avg_Sales=("Automobile_Sales", "mean"),
        Avg_Ad_Spend=("Advertising_Expenditure", "mean"),
    )
)

# Mengembalikan hasil groupby menjadi DataFrame (dibutuhkan px dan sns.barplot)
df.groupby("Region")["Count"].sum().reset_index()
```

### Filter, gabung, dan binning

```python
rec = df[df["Recession"] == 1].copy()          # .copy() mencegah SettingWithCopyWarning
non_rec = df[df["Recession"] == 0].copy()

df_merged = pd.merge(df, region_df, left_on="Region", right_on="region", how="left").drop(columns="region")

# Membulatkan ke kelipatan 0,5 agar garis tidak bergerigi
rec["ur_bin"] = (rec["unemployment_rate"] * 2).round() / 2
```

### Pilih agregasi dengan tepat

| Kata pada judul grafik | Agregasi |
|---|---|
| Total, jumlah, kumulatif | `.sum()` |
| Rata-rata, tipikal | `.mean()` |
| Banyaknya baris atau kejadian | `.count()` atau `.size()` |
| Nilai tengah, tahan terhadap pencilan | `.median()` |

Bila dua kelompok memiliki jumlah baris berbeda, bandingkan rata-rata per baris dan bukan total.

---

## 4. Matplotlib

### Kerangka dasar dan penyimpanan

```python
plt.figure(figsize=(12, 6))
# ... perintah plot ...
plt.title("Judul")
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y (satuan)")
plt.savefig("../outputs/nama-berkas.png", dpi=200, bbox_inches="tight")
plt.show()   # savefig dipanggil sebelum show agar berkas tidak kosong
```

### Line chart dari pandas

```python
avg_sales = df.groupby("Year")["Automobile_Sales"].mean()

avg_sales.plot(kind="line", figsize=(12, 6))
plt.xticks(range(1980, 2024, 2), rotation=75)
plt.text(1982.5, 650, "1981-82 Recession")      # anotasi pada koordinat data
```

### Sumbu ganda (twin axis)

```python
fig, ax1 = plt.subplots(figsize=(12, 6))
sns.lineplot(data=df_trends, x="Year", y="Avg_Sales", ax=ax1,
             color="tab:blue", marker="o", label="Automobile Sales")
ax1.set_ylabel("Average Automobile Sales", color="tab:blue")

ax2 = ax1.twinx()
sns.lineplot(data=df_trends, x="Year", y="Avg_Ad_Spend", ax=ax2,
             color="tab:orange", marker="s", label="Advertising Expenditure")
ax2.set_ylabel("Average Advertising Expenditure", color="tab:orange")

# Gabungkan legenda kedua sumbu agar tidak bertumpuk
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc="upper left")
ax2.get_legend().remove()
```

### Dua subplot berdampingan

```python
fig = plt.figure(figsize=(14, 6))

ax1 = fig.add_subplot(1, 2, 1)
sns.lineplot(data=rec, x="Year", y="GDP", errorbar=None, color="tab:red", ax=ax1, label="Recession")

ax2 = fig.add_subplot(1, 2, 2, sharex=ax1, sharey=ax1)   # skala sama agar adil dibandingkan
sns.lineplot(data=non_rec, x="Year", y="GDP", errorbar=None, color="tab:blue", ax=ax2, label="Non-Recession")
ax2.tick_params(labelleft=False)

fig.suptitle("Compare GDP during Recession and Non-Recession Period", fontsize=15)
fig.tight_layout(rect=[0, 0, 1, 0.95])
```

### Pie chart

```python
pie_data = df.groupby("Region")["Count"].sum()

# Versi dengan persentase pada irisan
plt.pie(pie_data, labels=pie_data.index, autopct="%1.1f%%", startangle=90)
plt.axis("equal")

# Versi dengan persentase di legenda (irisan kecil tidak saling menimpa)
plt.pie(pie_data, labels=pie_data.index)
plt.legend(
    [f"{i} ({k / pie_data.sum() * 100:.2f}%)" for i, k in zip(pie_data.index, pie_data)],
    loc="upper left",
)
```

Pie chart cocok untuk paling banyak 5 sampai 6 kategori. Bila ada irisan di bawah 3%, bar chart lebih mudah dibaca.

### Histogram dan scatter

```python
plt.hist(df["Mean_estimated_fire_brightness"], bins=20)

plt.scatter(x=rec["Consumer_Confidence"], y=rec["Automobile_Sales"])
```

---

## 5. Seaborn

```python
sns.set_theme(style="whitegrid", context="notebook")
```

| Tujuan | Kode |
|---|---|
| Bar rata-rata per kategori | `sns.barplot(data=d, x="Region", y="Mean_estimated_fire_brightness")` |
| Bar berkelompok | `sns.barplot(data=d, x="Vehicle_Type", y="Automobile_Sales", hue="Recession")` |
| Garis banyak kategori | `sns.lineplot(data=d, x="ur_bin", y="Automobile_Sales", hue="Vehicle_Type", style="Vehicle_Type", markers=True, dashes=False)` |
| Histogram per kelompok | `sns.histplot(data=df, x="Mean_estimated_fire_brightness", hue="Region")` |
| Histogram bertumpuk | `sns.histplot(..., hue="Region", multiple="stack")` |
| Bubble plot | `sns.scatterplot(data=d, x="Month", y="Automobile_Sales", size="Seasonality_Weight", hue="Seasonality_Weight")` |
| Sebaran dengan garis regresi | `sns.regplot(data=df, x="Mean_confidence", y="Mean_estimated_fire_radiative_power", line_kws={"color": "red"})` |

Catatan penting:

- `sns.lineplot` menghitung rata-rata dan pita kepercayaan 95% secara bawaan. Pita dimatikan dengan `errorbar=None`.
- Parameter `marker="o"` (tunggal) dipakai untuk satu seri. Parameter `markers=True` dipakai bersama `style=`. Nilai `markers="o"` bukan penggunaan yang dimaksud API.
- Mengganti label legenda hasil `hue` dari angka 0 dan 1:

```python
ax = sns.barplot(data=df_new, x="Vehicle_Type", y="Automobile_Sales", hue="Recession")
handles, _ = ax.get_legend_handles_labels()
ax.legend(handles=handles, labels=["Non-Recession", "Recession"])
```

- Memformat sumbu Y dengan pemisah ribuan:

```python
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
```

---

## 6. Folium

### Peta dengan marker per wilayah

```python
m = folium.Map(location=[-25.2744, 133.7751], zoom_start=4)

for _, row in df_region.iterrows():
    folium.CircleMarker(
        location=[row["Lat"], row["Long"]],
        radius=8,
        color="#800026",
        fill=True,
        fill_color="#e31a1c",
        fill_opacity=0.85,
        tooltip=f"Region {row['Region']}: {row['Count']:,.0f}",
    ).add_to(m)

m.save("../outputs/nama-peta.html")
```

### Menyiapkan GeoJSON dan tooltip

```python
urllib.request.urlretrieve(url, "geo.json")
with open("geo.json", "r", encoding="utf-8") as f:
    geo = json.load(f)

print(geo["type"])                          # FeatureCollection
print(geo["features"][0]["properties"])     # periksa nama properti untuk key_on

# Menyisipkan teks tooltip ke properti tiap fitur
for feature in geo["features"]:
    nama = feature["properties"]["name"]
    total = totals.get(nama)
    feature["properties"]["total_text"] = f"{total:,.0f}" if total is not None else "Tidak ada data"

folium.GeoJson(
    geo,
    style_function=lambda _: {"fillColor": "#fd8d3c", "color": "#bd0026", "weight": 1.5, "fillOpacity": 0.45},
    tooltip=folium.GeoJsonTooltip(fields=["name", "total_text"], aliases=["Negara:", "Total:"]),
).add_to(m)
```

### Choropleth

```python
sales_by_city = rec.groupby("City")["Automobile_Sales"].sum().reset_index()

choropleth = folium.Choropleth(
    geo_data=america_geo,
    data=sales_by_city,
    columns=["City", "Automobile_Sales"],
    key_on="feature.properties.name",     # harus sama dengan nilai pada kolom pertama
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Automobile Sales during Recession",
).add_to(america_map)

choropleth.geojson.add_child(
    folium.GeoJsonTooltip(fields=["name", "total_text"], aliases=["Wilayah:", "Penjualan:"], sticky=True)
)
```

Pemeriksaan sebelum memetakan: nilai pada kolom kunci (`City`) harus identik dengan `properties.name` pada GeoJSON, termasuk huruf besar dan kecil. Wilayah yang tidak cocok akan tampak abu-abu tanpa pesan galat.

---

## 7. Plotly Express

```python
fig = px.line(df_year, x="Year", y="Automobile_Sales", title="Judul")
fig = px.bar(df_type, x="Vehicle_Type", y="Automobile_Sales")
fig = px.pie(df_type, names="Vehicle_Type", values="Advertising_Expenditure")

# Bar bertumpuk per kategori warna
fig = px.bar(
    unemp_data, x="unemployment_rate", y="Automobile_Sales", color="Vehicle_Type",
    labels={"unemployment_rate": "Unemployment Rate", "Automobile_Sales": "Average of Automobile Sales"},
)

# Urutan kategori tetap (bulan tidak terurut abjad)
months = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]
fig = px.bar(df_m, x="Month", y="Count", category_orders={"Month": months})

# Template Mantine (perlu dmc.add_figure_templates())
fig = px.pie(df_m, values="Estimated_fire_area", names="Month", template="mantine_light")
```

Nama kolom pada `x`, `y`, `names`, `values`, dan `color` harus sama persis dengan kolom DataFrame. Kesalahan ketik menghasilkan `ValueError: Value of 'y' is not the name of a column`.

---

## 8. Dash: Layout dan Callback

### Kerangka aplikasi satu halaman

```python
app = Dash(__name__)
app.config.suppress_callback_exceptions = True   # perlu bila komponen dibuat dinamis

app.layout = html.Div([
    html.H1("Judul Dashboard", style={"textAlign": "center", "color": "#503D36", "fontSize": 26}),
    dcc.RadioItems(
        [{"label": "New South Wales", "value": "NSW"}, {"label": "Queensland", "value": "QL"}],
        "NSW", id="region", inline=True,
    ),
    dcc.Dropdown(df["Year"].unique(), value=2005, id="year"),
    html.Div([html.Div(id="pie-plot"), html.Div(id="bar-plot")], style={"display": "flex"}),
])

if __name__ == "__main__":
    app.run(debug=True)       # run_server sudah tidak tersedia pada Dash 4.5.2
```

### Callback dengan dua output

```python
@app.callback(
    [Output("pie-plot", "children"), Output("bar-plot", "children")],
    [Input("region", "value"), Input("year", "value")],
)
def reg_year_display(input_region, input_year):
    d = df[(df["Region"] == input_region) & (df["Year"] == input_year)]

    est = d.groupby("Month")["Estimated_fire_area"].mean().reset_index()
    pie_fig = px.pie(est, values="Estimated_fire_area", names="Month",
                     title=f"{input_region}: Monthly Average Estimated Fire Area in year {input_year}")

    veg = d.groupby("Month")["Count"].mean().reset_index()
    bar_fig = px.bar(veg, x="Month", y="Count",
                     title=f"{input_region}: Average Count of Pixels in year {input_year}")

    return [dcc.Graph(figure=pie_fig), dcc.Graph(figure=bar_fig)]
```

Aturan callback:

- Jumlah nilai yang dikembalikan sama dengan jumlah `Output`, dengan urutan yang sama.
- Output berjenis `children` menerima komponen (`dcc.Graph`), bukan objek figure. Untuk figure langsung, targetnya adalah `Output("id-graph", "figure")`.
- Callback tanpa `return` pada suatu cabang mengembalikan `None`, sehingga area tampil kosong.

### Mengaktifkan dan menonaktifkan komponen

```python
@app.callback(
    Output("select-year", "disabled"),
    Input("dropdown-statistics", "value"),
)
def update_input_container(report_type):
    return report_type != "Yearly Statistics"
```

### Dua baris, dua kolom

```python
return [
    html.Div(className="chart-item", children=[html.Div(R_chart1), html.Div(R_chart2)], style={"display": "flex"}),
    html.Div(className="chart-item", children=[html.Div(R_chart3), html.Div(R_chart4)], style={"display": "flex"}),
]
```

Setiap grafik harus muncul tepat satu kali. Memeriksa nama variabel pada blok `return` termasuk langkah wajib sebelum dashboard dianggap selesai.

---

## 9. Dash Mantine Components

### Pemetaan komponen

| Dash standar | Dash Mantine Components | Catatan |
|---|---|---|
| `html.H1` | `dmc.Title(order=1, ta="center")` | Perataan memakai `ta`, bukan `style` |
| `dcc.RadioItems` | `dmc.RadioGroup` berisi `dmc.Radio` | Nilai dipilih lewat `value` pada `RadioGroup` |
| `dcc.Dropdown` | `dmc.Select` | `data` berupa daftar string, `value` harus string |
| `html.Div` dengan `display: flex` | `dmc.Group` atau `dmc.Flex` | Jarak lewat `gap` |
| Pembagian kolom manual | `dmc.Grid` dan `dmc.GridCol(span=...)` | Mendukung titik henti responsif |
| Kotak pembungkus grafik | `dmc.Card(withBorder=True, shadow="sm", p="md")` | |
| Pembungkus halaman | `dmc.MantineProvider` | Wajib berada di paling luar |

### Layout lengkap (notebook 03)

```python
region_data = [["NSW", "New South Wales"], ["NT", "Northern Territory"], ["QL", "Queensland"],
               ["SA", "South Australia"], ["TA", "Tasmania"], ["VI", "Victoria"], ["WA", "Western Australia"]]

# Nilai pada dmc.Select harus string
year_option = [str(t) for t in sorted(df["Year"].unique())]

app = Dash(__name__)

app.layout = dmc.MantineProvider(
    dmc.Container(
        [
            dmc.Title("Australia Wildfire Dashboard", ta="center", size=26, mb="md"),
            dmc.Group(
                [
                    dmc.RadioGroup(
                        id="region", label="Select Region", value="NSW",
                        children=dmc.Group(
                            [dmc.Radio(label, value=code, variant="outline") for code, label in region_data],
                            mt="xs", gap="md",
                        ),
                    ),
                    dmc.Select(id="year", label="Select Year", data=year_option,
                               value=year_option[0], allowDeselect=False, w=150),
                ],
                gap="xl", align="flex-start", mt="xl",
            ),
            dmc.Grid(
                [
                    dmc.GridCol(dmc.Card(id="pie-plot", withBorder=True, shadow="sm", p="md"),
                                span={"base": 12, "md": 6}),
                    dmc.GridCol(dmc.Card(id="bar-plot", withBorder=True, shadow="sm", p="md"),
                                span={"base": 12, "md": 6}),
                ],
                gap="md", mt="xl",
            ),
        ],
        size="xl", py="xl",
    )
)
```

### Callback dengan perlindungan input kosong

```python
@app.callback(
    [Output("pie-plot", "children"), Output("bar-plot", "children")],
    [Input("region", "value"), Input("year", "value")],
)
def reg_year_display(input_region, input_year):
    if input_region is None or input_year in (None, ""):
        raise PreventUpdate

    d = df[(df["Region"] == input_region) & (df["Year"] == int(input_year))]   # int(): Select memberi string
    # ... bangun fig1 dan fig2 dengan template="mantine_light" ...
    return [dcc.Graph(figure=fig1), dcc.Graph(figure=fig2)]
```

Perbedaan perilaku yang perlu diingat:

- `dmc.Select` mengembalikan string, sedangkan kolom `Year` berupa integer. Konversi `int()` diperlukan sebelum filter.
- `app.run(debug=True, port=8060)` dipakai agar tidak bentrok dengan aplikasi lain pada port bawaan 8050.
- Verifikasi pada lingkungan penyusunan: layout notebook 03 berhasil dibangun dengan dash 4.5.2 dan dash-mantine-components 3.1.0. Pengujian tersebut hanya mencakup pembuatan layout, belum menjalankan server dan callback.

---

## 10. Pola Dashboard yang Mudah Dirawat

Pisahkan data, pembuat grafik, layout, dan callback. Setiap grafik menjadi satu fungsi kecil sehingga mudah diuji dan tidak terduplikasi.

```text
dashboard/
├── data.py        # memuat dan membersihkan data
├── figures.py     # fungsi pembuat grafik, murni (DataFrame masuk, figure keluar)
├── layout.py      # struktur tampilan
├── callbacks.py   # logika interaksi
└── app.py         # titik masuk
```

Contoh `figures.py` untuk laporan resesi:

```python
import plotly.express as px


def recession_sales_by_year(rec):
    d = rec.groupby("Year")["Automobile_Sales"].mean().reset_index()
    return px.line(d, x="Year", y="Automobile_Sales", title="Automobile Sales in Recession Period")


def recession_sales_by_type(rec):
    d = rec.groupby("Vehicle_Type")["Automobile_Sales"].mean().reset_index()
    return px.bar(d, x="Vehicle_Type", y="Automobile_Sales",
                  title="Average Number of Vehicles Sold by Vehicle Type in Recession Period")


def recession_ad_share(rec):
    d = rec.groupby("Vehicle_Type")["Advertising_Expenditure"].sum().reset_index()
    return px.pie(d, names="Vehicle_Type", values="Advertising_Expenditure",
                  title="Total Expenditure Share by Vehicle Type during Recession")


def recession_unemployment_effect(rec):
    d = rec.groupby(["unemployment_rate", "Vehicle_Type"])["Automobile_Sales"].mean().reset_index()
    return px.bar(d, x="unemployment_rate", y="Automobile_Sales", color="Vehicle_Type",
                  labels={"unemployment_rate": "Unemployment Rate",
                          "Automobile_Sales": "Average of Automobile Sales"},
                  title="Effect of Unemployment Rate on Vehicle Type and Sales")
```

Contoh `callbacks.py` yang memakai fungsi tersebut:

```python
from dash import Input, Output, dcc, html


def _grid(figs):
    graphs = [html.Div(dcc.Graph(figure=f), style={"flex": "1"}) for f in figs]
    return [
        html.Div(graphs[:2], style={"display": "flex"}),
        html.Div(graphs[2:], style={"display": "flex"}),
    ]


def register(app, df, figures):
    @app.callback(Output("select-year", "disabled"), Input("dropdown-statistics", "value"))
    def toggle_year(report_type):
        return report_type != "Yearly Statistics"

    @app.callback(
        Output("output-container", "children"),
        [Input("dropdown-statistics", "value"), Input("select-year", "value")],
    )
    def update_output(report_type, year):
        if report_type == "Recession Period Statistics":
            rec = df[df["Recession"] == 1]
            return _grid([
                figures.recession_sales_by_year(rec),
                figures.recession_sales_by_type(rec),
                figures.recession_ad_share(rec),
                figures.recession_unemployment_effect(rec),
            ])
        if report_type == "Yearly Statistics" and year:
            return _grid(figures.yearly_figures(df, year))
        return html.P("Pilih jenis laporan dan tahun.")
```

Fungsi `yearly_figures` mengikuti pola yang sama dan mengembalikan daftar empat figure. Cabang terakhir memberi umpan balik pada pengguna ketika pilihan belum lengkap. Untuk judul bertuliskan "Total Monthly", agregasi pada grafik bulanan memakai `.sum()`.

---

## 11. Kesalahan Umum dan Cara Memperbaiki

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `ValueError: Value of 'y' is not the name of a column` | Salah ketik nama kolom, misalnya `Automobiles_Sales` | Cocokkan dengan `df.columns` atau `d.columns` |
| Satu grafik tampil dua kali dan satu grafik hilang | Variabel salah pada blok `return` (`R_chart2` dipakai dua kali) | Periksa keempat grafik muncul tepat satu kali |
| Cabang `elif` selalu dieksekusi | `elif(input_year, kondisi)` membentuk tuple yang selalu bernilai benar | Gunakan `elif input_year and kondisi:` |
| Dashboard kosong tanpa galat | Cabang callback tidak mengembalikan apa pun | Tambahkan `return` bawaan di akhir fungsi |
| Filter tahun tidak menghasilkan baris pada Mantine | `dmc.Select` mengembalikan string | `int(input_year)` |
| Judul "Total" tetapi angkanya rata-rata | Agregasi `.mean()` pada grafik berjudul total | Samakan agregasi dengan judul |
| Total dua kelompok tampak berbeda jauh | Jumlah baris tiap kelompok tidak sama | Bandingkan rata-rata per baris |
| `SettingWithCopyWarning` | Menulis kolom baru pada irisan DataFrame | `df[...].copy()` |
| Gambar tersimpan kosong atau galat `FileNotFoundError` | `show()` dipanggil sebelum `savefig`, atau folder tujuan belum ada | `os.makedirs(..., exist_ok=True)` lalu `savefig` sebelum `show` |
| Persentase pie saling menimpa | Irisan kecil berdekatan | Pindahkan persentase ke legenda atau ganti ke bar chart |
| Peta choropleth tidak berwarna untuk sebagian wilayah | Nilai kunci tidak cocok dengan `properties.name` | Bandingkan himpunan nama pada data dan GeoJSON |
| Bulan terurut abjad pada grafik | Kolom berisi nama bulan sebagai teks | `category_orders` atau kolom `Categorical` terurut |
| Legenda seaborn menampilkan 0 dan 1 | `hue` memakai kolom biner | Ganti label dengan `ax.legend(handles=..., labels=...)` |
| Rentang tahun tidak cocok dengan data | Dropdown dibuat dari angka tetap | `sorted(df["Year"].unique())` |
| Notebook gagal saat data tidak terunduh | URL dataset eksternal tidak dapat diakses | Simpan salinan lokal pada folder `data/` |

---

## 12. Kerangka Menulis Kesimpulan

Pola tiga kalimat untuk setiap grafik:

1. **Observasi.** Apa yang terlihat, disertai angka. Contoh: "Rata-rata luas area kebakaran mencapai 266,94 km2 pada 2011."
2. **Pembanding.** Dibandingkan dengan apa. Contoh: "Nilai ini lebih dari empat kali lipat tahun 2010 (62,43 km2)."
3. **Batasan.** Apa yang tidak dapat disimpulkan. Contoh: "Grafik tidak menunjukkan penyebab lonjakan tersebut."

Daftar periksa sebelum menulis "berpengaruh", "menyebabkan", atau "berkorelasi":

- Apakah koefisien korelasi sudah dihitung (`df[["x", "y"]].corr()`)?
- Apakah ada variabel ketiga yang mungkin memengaruhi keduanya?
- Apakah satuan disebut dengan benar (unit kendaraan atau nilai uang, Kelvin atau megawatt)?
- Apakah dua kelompok yang dibandingkan memiliki ukuran yang setara?
- Apakah dataset bersifat sintetis atau nyata?

---

## 13. Rujukan Resmi

| Topik | Tautan |
|---|---|
| pandas | https://pandas.pydata.org/docs/ |
| Matplotlib | https://matplotlib.org/stable/ |
| seaborn | https://seaborn.pydata.org/ |
| Folium | https://python-visualization.github.io/folium/ |
| Plotly Python | https://plotly.com/python/ |
| Dash | https://dash.plotly.com/ |
| Dash Mantine Components | https://www.dash-mantine-components.com/ |
| NASA FIRMS (sumber data kebakaran) | https://firms.modaps.eosdis.nasa.gov/ |