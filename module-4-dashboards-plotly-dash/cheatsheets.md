# Cheatsheet: Dashboards dengan Plotly dan Dash

Contekan ini merangkum teknik yang dipakai di tujuh notebook Module 4:

| No | Notebook | Topik |
|---|---|---|
| 01 | `01_basic_plotly_charts` | Grafik Plotly: `graph_objects` dan `express` |
| 02 | `02_dash_basics_html_core_components` | Dash dasar dengan `html` dan `dcc` |
| 03 | `03_dash_core_mantine_components` | Dash dengan Dash Mantine Components (DMC) |
| 04 | `04_dcc_html_user_input_callbacks` | Input pengguna dan callback (`html` + `dcc`) |
| 05 | `05_dcc_mantine_user_input_callbacks` | Input pengguna dan callback (DMC) |
| 06 | `06_flight_delay_time_statistics_dashboard_dcc_html` | Dashboard keterlambatan penerbangan (`html` + `dcc`) |
| 07 | `07_flight_delay_time_statistics_dashboard_dcc_mantine` | Dashboard keterlambatan penerbangan (DMC) |

Setiap bagian berisi template kode siap copy, tabel parameter, dan daftar kesalahan yang sering muncul.

---

## Daftar Isi

1. [Setup cepat](#1-setup-cepat)
2. [Plotly: graph_objects dan express](#2-plotly-graph_objects-dan-express)
3. [Tujuh jenis grafik](#3-tujuh-jenis-grafik)
4. [Merapikan dan menyimpan grafik](#4-merapikan-dan-menyimpan-grafik)
5. [Pandas untuk menyiapkan data grafik](#5-pandas-untuk-menyiapkan-data-grafik)
6. [Dash dasar: app, layout, run](#6-dash-dasar-app-layout-run)
7. [Komponen html dan dcc](#7-komponen-html-dan-dcc)
8. [Callback: input pengguna](#8-callback-input-pengguna)
9. [Dash Mantine Components (DMC)](#9-dash-mantine-components-dmc)
10. [html + dcc dibanding DMC](#10-html--dcc-dibanding-dmc)
11. [Pola dashboard siap pakai](#11-pola-dashboard-siap-pakai)
12. [Menjalankan app dan port](#12-menjalankan-app-dan-port)
13. [Error umum dan solusinya](#13-error-umum-dan-solusinya)
14. [Glosarium](#14-glosarium)

---

## 1. Setup cepat

### Instalasi

```bash
pip install dash dash-mantine-components plotly pandas numpy
```

### Import per notebook

```python
# Notebook 01: grafik Plotly
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
```

```python
# Notebook 02 dan 06: Dash dengan html + dcc
import dash
import pandas as pd
import plotly.express as px
from dash import dcc, html
```

```python
# Notebook 04 dan 06: callback dengan html + dcc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
```

```python
# Notebook 03, 05, 07: Dash Mantine Components
import dash_mantine_components as dmc
import pandas as pd
import plotly.express as px
from dash import Dash, _dash_renderer, dcc
from dash.dependencies import Input, Output
from dash.exceptions import PreventUpdate

dmc.add_figure_templates()                    # daftarkan tema Plotly "mantine_light"
_dash_renderer._set_react_version("19.2.4")   # wajib untuk DMC, panggil sebelum membuat app
```

### Membaca dataset airline

```python
airline_data = pd.read_csv(
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv",
    encoding="ISO-8859-1",
    dtype={
        "Div1Airport": str,
        "Div1TailNum": str,
        "Div2Airport": str,
        "Div2TailNum": str,
    },
)
```

| Parameter | Fungsi |
|---|---|
| `encoding="ISO-8859-1"` | Membaca karakter file dengan benar |
| `dtype={...: str}` | Memaksa empat kolom bertipe teks agar tidak muncul peringatan tipe campuran |

---

## 2. Plotly: graph_objects dan express

| | `plotly.graph_objects` (`go`) | `plotly.express` (`px`) |
|---|---|---|
| Level | Rendah, kontrol penuh | Tinggi, sintaks ringkas |
| Cara kerja | Buat `go.Figure()`, lalu `add_trace(...)` | Satu fungsi, misalnya `px.bar(...)` |
| Judul dan label | Lewat `update_layout(...)` | Langsung di parameter `title=` |
| Dipakai di notebook | Scatter dan line | Bar, histogram, bubble, pie, sunburst, serta line di dashboard |

Plotly express memakai graph objects di balik layar. Keduanya menghasilkan objek `Figure` yang sama, jadi `update_layout` dan `update_xaxes` bisa dipakai di keduanya.

---

## 3. Tujuh jenis grafik

### Kapan memakai apa

| Grafik | Cocok untuk | Fungsi |
|---|---|---|
| Scatter | Hubungan dua variabel | `go.Scatter(mode="markers")` |
| Line | Perubahan nilai seiring waktu | `go.Scatter(mode="lines")` atau `px.line` |
| Bar | Membandingkan nilai antar kategori | `px.bar` |
| Histogram | Distribusi data kontinu | `px.histogram` |
| Bubble | Hubungan 3 variabel atau lebih (ukuran sebagai variabel ketiga) | `px.scatter(size=...)` |
| Pie | Proporsi bagian terhadap keseluruhan | `px.pie` |
| Sunburst | Data hierarkis dalam lingkaran berlapis | `px.sunburst` |

### Scatter plot (graph_objects)

```python
fig = go.Figure()
fig.add_trace(
    go.Scatter(x=age_array, y=income_array, mode="markers", marker=dict(color="blue"))
)
fig.update_layout(title="Economic Survey", xaxis_title="Age", yaxis_title="Income")
fig.show()
```

| `mode` | Hasil |
|---|---|
| `"markers"` | Titik saja (scatter) |
| `"lines"` | Garis saja |
| `"lines+markers"` | Garis plus titik |

### Line plot (graph_objects)

```python
fig = go.Figure()
fig.add_trace(
    go.Scatter(x=months_array, y=numberofbicyclessold_array, mode="lines", marker=dict(color="green"))
)
fig.update_layout(title="Bicycle Sales", xaxis_title="Months", yaxis_title="Number of Bicycles Sold")
fig.show()
```

### Bar chart (express)

```python
fig = px.bar(x=grade_array, y=score_array, title="Pass Percentage of Classes")
fig.show()

# Dengan dataframe
fig = px.bar(bar_data, x="DestState", y="Flights", title="Flights to Destination State")
```

### Histogram (express)

```python
fig = px.histogram(x=heights_array, title="Distribution of Heights")
fig.show()
```

Histogram hanya butuh `x`. Plotly menghitung sendiri jumlah data di tiap rentang (bin).

### Bubble chart (express)

```python
fig = px.scatter(
    bub_data,
    x="City",
    y="NumberofCrimes",
    size="NumberofCrimes",    # ukuran gelembung
    hover_name="City",        # judul tooltip
    title="Crime Statistics",
    size_max=60,              # ukuran gelembung terbesar
)
```

Bubble chart adalah `px.scatter` dengan tambahan `size=`.

### Pie chart (express)

```python
fig = px.pie(values=exp_percent, names=household_categories, title="Household Expenditure")

# Dengan dataframe
fig = px.pie(data, values="Flights", names="DistanceGroup", title="Distance group proportion by flights")
```

| Parameter | Arti |
|---|---|
| `values` | Nilai yang menentukan besar irisan |
| `names` | Label tiap irisan |

### Sunburst chart (express)

Ada dua cara menyusun hierarki.

```python
# Cara 1: kolom nama, induk, dan nilai
data = dict(
    character=["Eve", "Cain", "Seth", "Enos", "Noam", "Abel", "Awan", "Enoch", "Azura"],
    parent=["", "Eve", "Eve", "Seth", "Seth", "Eve", "Eve", "Awan", "Eve"],
    value=[10, 14, 12, 10, 2, 6, 6, 4, 4],
)
fig = px.sunburst(data, names="character", parents="parent", values="value", title="Family Chart")

# Cara 2: jalur kolom dari akar ke daun
fig = px.sunburst(data, path=["Month", "DestStateName"], values="Flights", title="Flight Distribution Hierarchy")
```

| Parameter | Arti |
|---|---|
| `names` | Nama tiap simpul |
| `parents` | Induk dari tiap simpul. Akar diberi `""` |
| `values` | Nilai yang menentukan besar sektor |
| `path` | Urutan kolom dari akar sampai daun. Lingkaran paling dalam adalah elemen pertama |

---

## 4. Merapikan dan menyimpan grafik

| Kode | Fungsi |
|---|---|
| `fig.update_layout(title=..., xaxis_title=..., yaxis_title=...)` | Judul grafik dan judul sumbu |
| `fig.update_xaxes(...)` | Mengatur sumbu X (tick, rentang) |
| `fig.add_trace(go.Scatter(...))` | Menambah satu seri data |
| `fig.write_html("path.html", include_plotlyjs="cdn")` | Menyimpan grafik interaktif ke file HTML |
| `fig.show()` | Menampilkan grafik di notebook |

### Pola penyimpanan

```python
fig.write_html("../outputs/plotly_bar_plot.html", include_plotlyjs="cdn")
fig.show()
```

| Parameter | Arti |
|---|---|
| `include_plotlyjs="cdn"` | File HTML memuat plotly.js dari CDN. Ukuran file kecil, tetapi butuh internet saat dibuka |

Folder `../outputs/` harus sudah ada sebelum `write_html` dijalankan.

### Tooltip kustom (`hovertemplate`)

```python
go.Scatter(
    x=line_data["Month"],
    y=line_data["ArrDelay"],
    mode="lines+markers",
    hovertemplate="Month: %{x}<br>Average Flight Delay: %{y} mnt<extra></extra>",
)
```

| Bagian | Arti |
|---|---|
| `%{x}`, `%{y}` | Nilai X dan Y titik yang disorot |
| `<br>` | Pindah baris |
| `<extra></extra>` | Menyembunyikan kotak nama seri di samping tooltip |

### Sumbu bulan (1 sampai 12)

```python
# Cara 1: tick berurutan setiap 1
fig.update_xaxes(tickmode="linear", tick0=1, dtick=1, range=[0.5, 12.5])

# Cara 2: tick diganti nama bulan
fig.update_xaxes(
    tickmode="array",
    tickvals=list(range(1, 13)),
    ticktext=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    range=[0.5, 12.5],
)
```

`range=[0.5, 12.5]` memberi ruang di kiri dan kanan agar titik bulan 1 dan 12 tidak menempel ke tepi.

### Parameter umum `px.line` yang dipakai

| Parameter | Arti | Contoh |
|---|---|---|
| `color` | Satu garis per nilai kolom ini | `"Reporting_Airline"` |
| `markers=True` | Menampilkan titik di tiap data | `True` |
| `labels={...}` | Mengganti nama kolom di tampilan | `{"ArrDelay": "Average Flight Delay"}` |
| `template` | Tema tampilan | `"mantine_light"` |
| `color_discrete_sequence` | Daftar warna untuk kategori | `px.colors.qualitative.Dark24` |

---

## 5. Pandas untuk menyiapkan data grafik

Dataset airline: 27.000 baris x 110 kolom.

| Tujuan | Kode |
|---|---|
| Ambil sampel acak yang bisa diulang | `data = airline_data.sample(n=500, random_state=42)` |
| Lihat bentuk data | `data.shape` |
| Filter satu tahun | `df = airline_data[airline_data["Year"] == int(entered_year)]` |
| Filter rentang bulan | `df[df["Month"].between(start_month, end_month)]` |
| Gabung dua syarat | `(df["Year"] == 2010) & (df["Month"].between(1, 6))` |
| Rata-rata per kelompok | `df.groupby("Month")["ArrDelay"].mean().reset_index()` |
| Jumlah per kelompok | `df.groupby("DestState")["Flights"].sum().reset_index()` |
| Kelompok dua kolom | `df.groupby(["Month", "Reporting_Airline"])["CarrierDelay"].mean().reset_index()` |
| Isi nilai kosong | `data["ArrDelay"] = data["ArrDelay"].fillna(0)` |
| Hitung nilai kosong | `data["ArrDelay"].isna().sum()` |

### Mengapa `reset_index()`

`groupby` menjadikan kolom kelompok sebagai indeks. `reset_index()` mengembalikannya menjadi kolom biasa supaya bisa dipakai sebagai `x=` atau `y=` di Plotly.

### Resep data per grafik

| Grafik | Persiapan data |
|---|---|
| Scatter jarak vs waktu berangkat | Langsung kolom `Distance` dan `DepTime` dari sampel |
| Line keterlambatan per bulan | `groupby("Month")["ArrDelay"].mean()` |
| Bar penerbangan per negara bagian | `groupby("DestState")["Flights"].sum()` |
| Histogram keterlambatan | `ArrDelay` setelah `fillna(0)` |
| Bubble penerbangan per maskapai | `groupby("Reporting_Airline")["Flights"].sum()` |
| Pie kelompok jarak | `Flights` dan `DistanceGroup` |
| Sunburst bulan dan negara bagian | `path=["Month", "DestStateName"]`, `values="Flights"` |

> Nilai kosong yang diisi 0 dianggap tidak terlambat. Pilihan ini menyederhanakan histogram, tetapi mengubah angka sebenarnya.

---

## 6. Dash dasar: app, layout, run

### Kerangka paling kecil

```python
from dash import Dash, dcc, html

app = Dash()

app.layout = html.Div(
    children=[
        html.H1("Judul"),
        html.P("Deskripsi"),
        dcc.Graph(figure=fig),
    ]
)

if __name__ == "__main__":
    app.run()
```

### Tiga bagian utama

| Bagian | Fungsi |
|---|---|
| `app = Dash()` | Membuat aplikasi |
| `app.layout = ...` | Menentukan tampilan (pohon komponen) |
| `app.run()` | Menjalankan server lokal |

> `dash.Dash(__name__)` (notebook 02) dan `Dash()` (notebook lain) sama-sama berjalan di notebook ini.

### Dua jenis dashboard

| Jenis | Ciri | Notebook |
|---|---|---|
| Statis | Grafik dibuat sekali di luar layout lalu dipasang dengan `dcc.Graph(figure=fig)` | 02, 03 |
| Interaktif | Grafik dibuat ulang di dalam fungsi callback saat input berubah | 04, 05, 06, 07 |

---

## 7. Komponen html dan dcc

### Komponen yang dipakai

| Komponen | Fungsi | Contoh |
|---|---|---|
| `html.Div` | Wadah pengelompokan | `html.Div(children=[...], style={...})` |
| `html.H1` | Judul besar | `html.H1("Airline Performance Dashboard")` |
| `html.P` | Paragraf | `html.P("Deskripsi grafik")` |
| `html.Br` | Baris kosong | `html.Br()` |
| `dcc.Graph` | Menampilkan grafik Plotly | `dcc.Graph(id="line-plot")` |
| `dcc.Input` | Kotak input | `dcc.Input(id="input-year", value="2010", type="number")` |

### Properti utama

| Properti | Arti |
|---|---|
| `id` | Nama unik komponen. Callback memakainya untuk menemukan komponen |
| `children` | Isi komponen (teks atau komponen lain) |
| `style` | Dictionary gaya CSS |
| `figure` | Isi grafik pada `dcc.Graph` |
| `value` | Nilai saat ini pada komponen input |
| `type="number"` | Kotak input hanya menerima angka |

### Gaya (`style`)

```python
style={"textAlign": "center", "color": "#503D36", "font-size": 50}
```

| Kunci | Fungsi |
|---|---|
| `textAlign` | Rata teks (`"center"`) |
| `color` | Warna teks (kode hex) |
| `font-size` | Ukuran font |
| `width`, `height` | Lebar dan tinggi, misalnya `"200px"` |
| `display: "flex"` | Susunan berdampingan (dipakai di dashboard 06) |

### Susunan berdampingan dengan flex

```python
html.Div(
    [
        html.Div(dcc.Graph(id="carrier-plot")),
        html.Div(dcc.Graph(id="weather-plot")),
    ],
    style={"display": "flex"},
)
```

### Lebar sebagian

```python
html.Div(dcc.Graph(id="late-plot"), style={"width": "65%"})
```

---

## 8. Callback: input pengguna

**Callback** menghubungkan input pengguna dengan output. Saat input berubah, Dash menjalankan fungsi Python lalu memperbarui output.

```
Pengguna mengubah input  ->  fungsi callback berjalan  ->  grafik diperbarui
```

### Anatomi callback

```python
from dash.dependencies import Input, Output

@app.callback(
    Output(component_id="line-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    df = airline_data[airline_data["Year"] == int(entered_year)]
    line_data = df.groupby("Month")["ArrDelay"].mean().reset_index()

    fig = go.Figure(
        go.Scatter(
            x=line_data["Month"],
            y=line_data["ArrDelay"],
            mode="lines+markers",
            marker=dict(color="green"),
        )
    )
    fig.update_layout(
        title="Month vs Average Flight Delay Time",
        xaxis_title="Month",
        yaxis_title="Average Delay Time",
    )
    fig.update_xaxes(tickmode="linear", tick0=1, dtick=1, range=[0.5, 12.5])
    return fig
```

### Bentuk singkat

```python
@app.callback(Output("line-plot", "figure"), Input("input-year", "value"))
```

### Aturan callback

| Aturan | Penjelasan |
|---|---|
| `Input(id, properti)` | Komponen yang diamati. Untuk kotak input, propertinya `value` |
| `Output(id, properti)` | Komponen yang diperbarui. Untuk `dcc.Graph`, propertinya `figure` |
| Parameter fungsi | Jumlah dan urutannya sama dengan daftar `Input` |
| Nilai `return` | Jumlah dan urutannya sama dengan daftar `Output` |
| `id` | Harus sama persis dengan `id` di layout |
| Decorator | Letakkan tepat di atas `def` |

### Beberapa Output sekaligus

```python
@app.callback(
    Output("line-plot", "figure"),
    Output("bar-plot", "figure"),
    Input("input-year", "value"),
)
def get_graph(entered_year):
    ...
    return fig_line, fig_bar     # urutan sama dengan Output
```

Notebook 07 menulis Output dan Input dalam bentuk list, hasilnya sama:

```python
@app.callback(
    [Output("carrier-plot", "figure"), Output("weather-plot", "figure")],
    [Input("input-year", "value"), Input("input-month", "value")],
)
```

### Beberapa Input sekaligus

```python
@app.callback(
    [...Output...],
    [Input("input-year", "value"), Input("input-month", "value")],
)
def get_graph(entered_year, month_range):
    ...
```

### Mencegah update saat input kosong

```python
from dash.exceptions import PreventUpdate

def get_graph(entered_year):
    if entered_year in (None, ""):
        raise PreventUpdate          # grafik tetap seperti sebelumnya
    df = airline_data[airline_data["Year"] == int(entered_year)]
    ...
```

Tanpa `PreventUpdate`, kotak input yang dikosongkan membuat `int(None)` error (terjadi di notebook 04 dan 06, ditangani di 05 dan 07).

### Tipe nilai dari input

| Komponen | `value` |
|---|---|
| `dcc.Input(type="number")` | Angka atau string, jadi ubah dengan `int(...)` |
| `dmc.NumberInput` | Angka (atau `None`/`""` saat kosong) |
| `dmc.RangeSlider` | List dua angka, misalnya `[1, 12]` |

---

## 9. Dash Mantine Components (DMC)

DMC adalah kumpulan komponen UI modern berbasis Mantine. Notebook memakainya untuk tampilan yang lebih rapi tanpa menulis CSS manual.

### Syarat wajib

```python
import dash_mantine_components as dmc
from dash import Dash, _dash_renderer, dcc

dmc.add_figure_templates()
_dash_renderer._set_react_version("19.2.4")

app = Dash()
app.layout = dmc.MantineProvider(   # semua komponen DMC dibungkus di sini
    ...
)
```

| Syarat | Fungsi |
|---|---|
| `dmc.add_figure_templates()` | Mendaftarkan tema grafik Plotly seperti `"mantine_light"` |
| `_dash_renderer._set_react_version(...)` | Menyamakan versi React dengan yang dibutuhkan DMC |
| `dmc.MantineProvider(...)` | Pembungkus terluar layout |

### Komponen yang dipakai

| Komponen | Fungsi | Contoh |
|---|---|---|
| `dmc.MantineProvider` | Pembungkus semua komponen DMC | `dmc.MantineProvider(dmc.Container(...))` |
| `dmc.Container` | Wadah utama dengan lebar terbatas | `dmc.Container([...], size="xl", py="xl")` |
| `dmc.Title` | Judul | `dmc.Title("...", order=1, ta="center", c="#1E3B2F")` |
| `dmc.Text` | Paragraf | `dmc.Text("...", ta="center", c="#7F8C6A", mb="md")` |
| `dmc.Card` | Kartu pembungkus grafik | `dmc.Card(dcc.Graph(...), withBorder=True, shadow="sm", p="md")` |
| `dmc.Grid` | Baris grid 12 kolom | `dmc.Grid([...], gap="md")` |
| `dmc.GridCol` | Satu kolom di dalam grid | `dmc.GridCol(child, span={"base": 12, "md": 6})` |
| `dmc.Group` | Susunan sejajar (horizontal) | `dmc.Group([...], gap="md", align="flex-start")` |
| `dmc.Box` | Wadah kosong tanpa gaya | `dmc.Box([...], w=480)` |
| `dmc.NumberInput` | Kotak input angka | `dmc.NumberInput(id="input-year", value=2010, allowDecimal=False)` |
| `dmc.RangeSlider` | Slider dua ujung | `dmc.RangeSlider(id="input-month", min=1, max=12, value=[1, 12])` |

### Properti gaya singkat

| Properti | Kepanjangan | Contoh |
|---|---|---|
| `ta` | text-align | `ta="center"` |
| `c` | color | `c="#1E3B2F"` |
| `mb`, `mt` | margin bottom, margin top | `mb="md"`, `mt="xl"` |
| `p` | padding | `p="md"` |
| `py` | padding atas dan bawah | `py="xl"` |
| `w` | width | `w=200` |
| `fw` | font-weight | `fw=500` |
| `size` | ukuran komponen | `size="lg"`, `size="xl"` |
| `order` | tingkat judul (1 sampai 6) | `order=1` |

Ukuran spasi memakai token `"xs"`, `"sm"`, `"md"`, `"lg"`, `"xl"`.

### Properti `dmc.Card`

| Properti | Fungsi |
|---|---|
| `withBorder=True` | Garis tepi kartu |
| `shadow="sm"` | Bayangan tipis |
| `radius="md"` | Sudut membulat |
| `p="md"` | Jarak isi dari tepi kartu |

### Grid responsif

```python
dmc.Grid(
    [
        dmc.GridCol(dmc.Card(dcc.Graph(id="line-plot")), span={"base": 12, "md": 6}),
        dmc.GridCol(dmc.Card(dcc.Graph(id="bar-plot")), span={"base": 12, "md": 6}),
    ],
    gap="md",
)
```

| `span` | Arti |
|---|---|
| `{"base": 12}` | Layar kecil: satu kolom penuh (12 dari 12) |
| `{"md": 6}` | Layar sedang ke atas: setengah lebar, dua grafik berdampingan |
| `{"md": 12}` | Layar sedang ke atas: lebar penuh |

### Parameter `dmc.NumberInput`

| Parameter | Arti | Contoh |
|---|---|---|
| `id` | Pengenal untuk callback | `"input-year"` |
| `label` | Label di atas kotak | `"Input year"` |
| `value` | Nilai awal | `2010` |
| `allowDecimal=False` | Hanya bilangan bulat | `False` |
| `size` | Ukuran kotak | `"lg"` |
| `w` | Lebar | `200` |

### Parameter `dmc.RangeSlider`

| Parameter | Arti | Contoh |
|---|---|---|
| `min`, `max`, `step` | Batas dan langkah | `1`, `12`, `1` |
| `value` | Nilai awal `[bawah, atas]` | `[1, 12]` |
| `minRange` | Selisih minimum antar dua ujung | `0` |
| `marks` | Label di bawah slider | `[{"value": 1, "label": "Jan"}, ...]` |
| `updatemode` | Kapan callback jalan | `"mouseup"` (setelah tombol mouse dilepas) |

Membuat `marks` dari daftar nama bulan:

```python
month_name = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
marks_month = [{"value": i + 1, "label": b} for i, b in enumerate(month_name)]
```

### Tema Plotly dari DMC

```python
fig = px.line(line_data, x="Month", y="ArrDelay", template="mantine_light")
```

Grafik ikut bernuansa Mantine, sehingga serasi dengan `dmc.Card` di sekelilingnya.

---

## 10. html + dcc dibanding DMC

| Kebutuhan | `html` + `dcc` | DMC |
|---|---|---|
| Wadah terluar | `html.Div(children=[...])` | `dmc.MantineProvider(dmc.Container([...]))` |
| Judul | `html.H1("...", style={"textAlign": "center", "color": "#503D36"})` | `dmc.Title("...", order=1, ta="center", c="#1E3B2F")` |
| Paragraf | `html.P("...")` | `dmc.Text("...")` |
| Input angka | `dcc.Input(type="number")` | `dmc.NumberInput(allowDecimal=False)` |
| Grafik | `dcc.Graph(id=...)` | `dcc.Graph(id=...)` di dalam `dmc.Card` |
| Grafik berdampingan | `html.Div(..., style={"display": "flex"})` | `dmc.Grid` dan `dmc.GridCol(span=...)` |
| Jarak antar elemen | `html.Br()` | `mb="md"`, `mt="xl"` |
| Slider | Tidak dipakai | `dmc.RangeSlider` |
| Tema grafik | Bawaan Plotly | `template="mantine_light"` |
| Setup tambahan | Tidak ada | `add_figure_templates()` dan `_set_react_version()` |

`dcc.Graph` dan seluruh logika callback sama di kedua pendekatan. Hanya komponen tampilan yang berbeda.

### Pasangan notebook

| Materi | Versi `html` + `dcc` | Versi DMC |
|---|---|---|
| Dashboard statis | 02 | 03 |
| Callback satu input | 04 | 05 |
| Dashboard 5 grafik | 06 | 07 |

---

## 11. Pola dashboard siap pakai

### Pola A: dashboard statis (notebook 02 dan 03)

```python
fig = px.pie(data, values="Flights", names="DistanceGroup", title="Distance group proportion by flights")

app = Dash()
app.layout = html.Div(
    children=[
        html.H1("Airline On-time Performance Dashboard",
                style={"textAlign": "center", "color": "#503D36", "font-size": 50}),
        html.P("Proportion of distance group (250 mile distance interval group) by flights",
               style={"textAlign": "center", "color": "#F57241"}),
        dcc.Graph(figure=fig),
    ]
)
```

Versi DMC (notebook 03):

```python
app.layout = dmc.MantineProvider(
    dmc.Container(
        [
            dmc.Title("Airline On-time Performance Dashboard", order=1, ta="center", c="#2F4A63"),
            dmc.Text("The average monthly arrival delay time and how it changes throughout the year",
                     ta="center", c="#5B91A3", mb="lg"),
            dmc.Card(dcc.Graph(figure=fig), withBorder=True, shadow="sm", radius="md", p="md"),
        ],
        size="lg",
        py="xl",
    )
)
```

### Pola B: satu input dan satu atau dua grafik (notebook 04 dan 05)

```python
app = Dash()
app.layout = dmc.MantineProvider(
    dmc.Container(
        [
            dmc.Title("Airline Performance Dashboard", ta="center", c="#1E3B2F", order=1),
            dmc.NumberInput(id="input-year", label="Input year", value=2010,
                            allowDecimal=False, size="lg", w=200, mt="xl", mb="md"),
            dmc.Grid(
                [
                    dmc.GridCol(dmc.Card(dcc.Graph(id="line-plot"), withBorder=True, shadow="sm", p="md"),
                                span={"base": 12, "md": 6}),
                    dmc.GridCol(dmc.Card(dcc.Graph(id="bar-plot"), withBorder=True, shadow="sm", p="md"),
                                span={"base": 12, "md": 6}),
                ],
                gap="md",
            ),
        ],
        size="xl",
        py="xl",
    )
)

@app.callback(
    Output("line-plot", "figure"),
    Output("bar-plot", "figure"),
    Input("input-year", "value"),
)
def get_graph(entered_year):
    if entered_year in (None, ""):
        raise PreventUpdate

    df = airline_data[airline_data["Year"] == int(entered_year)]
    line_data = df.groupby("Month")["ArrDelay"].mean().reset_index()
    bar_data = df.groupby("DestState")["Flights"].sum().reset_index()

    fig_line = px.line(line_data, x="Month", y="ArrDelay",
                       title="Month vs Average Flight Delay Time", template="mantine_light")
    fig_bar = px.bar(bar_data, x="DestState", y="Flights",
                     title="Flights to Destination State", template="mantine_light")

    fig_line.update_layout(xaxis_title="Month", yaxis_title="Average Flights Delay")
    fig_bar.update_layout(xaxis_title="Destination State", yaxis_title="Total Flights")
    return fig_line, fig_bar
```

### Pola C: dashboard 5 grafik dengan input tahun dan rentang bulan (notebook 07)

**1. Fungsi hitung rata-rata**

```python
def compute_info(airline_data, entered_year, month_range):
    start_month, end_month = month_range
    df = airline_data[
        (airline_data["Year"] == int(entered_year))
        & (airline_data["Month"].between(start_month, end_month))
    ]
    avg_carrier = df.groupby(["Month", "Reporting_Airline"])["CarrierDelay"].mean().reset_index()
    avg_weather = df.groupby(["Month", "Reporting_Airline"])["WeatherDelay"].mean().reset_index()
    avg_NAS = df.groupby(["Month", "Reporting_Airline"])["NASDelay"].mean().reset_index()
    avg_security = df.groupby(["Month", "Reporting_Airline"])["SecurityDelay"].mean().reset_index()
    avg_late = df.groupby(["Month", "Reporting_Airline"])["LateAircraftDelay"].mean().reset_index()
    return avg_carrier, avg_weather, avg_NAS, avg_security, avg_late
```

**2. Layout dengan grid dari list `id`**

```python
graph_list = ["carrier-plot", "weather-plot", "nas-plot", "security-plot", "late-plot"]

dmc.Grid(
    [
        dmc.GridCol(
            dmc.Card(dcc.Graph(id=id_graph, style={"height": "420px"}),
                     withBorder=True, shadow="sm", p="md"),
            span={"base": 12, "md": 12 if id_graph == graph_list[-1] else 6},
        )
        for id_graph in graph_list
    ],
    gap="md",
    mt="xl",
)
```

Grafik kelima (terakhir) mendapat lebar penuh, empat lainnya setengah lebar.

**3. Fungsi bantu tampilan**

```python
def set_month_axis(fig):
    fig.update_xaxes(tickmode="array", tickvals=list(range(1, 13)), ticktext=month_labels)
    return fig

def style_fig(fig, y_title):
    fig.update_layout(
        legend=dict(orientation="h", yanchor="top", y=-0.2, xanchor="center", x=0.5, title_text=""),
        hovermode="closest",
        margin=dict(t=60, b=90, l=60, r=20),
        yaxis_title=y_title,
        xaxis_title=None,
    )
    return fig
```

**4. Callback dengan dua Input dan lima Output**

```python
@app.callback(
    [Output("carrier-plot", "figure"), Output("weather-plot", "figure"),
     Output("nas-plot", "figure"), Output("security-plot", "figure"),
     Output("late-plot", "figure")],
    [Input("input-year", "value"), Input("input-month", "value")],
)
def get_graph(entered_year, month_range):
    if entered_year in (None, "") or not month_range:
        raise PreventUpdate

    avg_carrier, avg_weather, avg_NAS, avg_security, avg_late = compute_info(
        airline_data, entered_year, month_range
    )

    carrier_fig = px.line(
        avg_carrier, x="Month", y="CarrierDelay", color="Reporting_Airline",
        color_discrete_sequence=px.colors.qualitative.Dark24, markers=True,
        labels={"Reporting_Airline": "Airline"}, template="mantine_light",
        title="Average carrier delay time (minutes) by airline",
    )
    carrier_fig = style_fig(carrier_fig, "Delay (minutes)")
    # ... ulangi untuk weather, NAS, security, dan late aircraft

    figs = [carrier_fig, weather_fig, NAS_fig, security_fig, late_fig]
    return [set_month_axis(f) for f in figs]
```

### Lima jenis penundaan di dashboard 06 dan 07

| Kolom | Arti | `id` grafik |
|---|---|---|
| `CarrierDelay` | Penundaan akibat maskapai | `carrier-plot` |
| `WeatherDelay` | Penundaan akibat cuaca | `weather-plot` |
| `NASDelay` | Penundaan sistem penerbangan nasional (National Air System) | `nas-plot` |
| `SecurityDelay` | Penundaan akibat keamanan | `security-plot` |
| `LateAircraftDelay` | Penundaan akibat pesawat terlambat | `late-plot` |

Tahun yang dipakai di dashboard ini berada pada rentang 2010 sampai 2020.

---

## 12. Menjalankan app dan port

```python
if __name__ == "__main__":
    app.run()                                              # port 8050, tampil inline
    app.run(port=8070)                                     # port lain
    app.run(debug=True, port=8080)                         # mode debug
    app.run(jupyter_mode="external")                       # buka di tab browser baru
    app.run(port=8080, jupyter_mode="external", debug=True)
```

| Argumen | Fungsi |
|---|---|
| `port` | Nomor port server. Bawaan 8050 |
| `debug=True` | Mode pengembangan: pesan error rinci dan reload otomatis |
| `jupyter_mode="external"` | Dashboard terbuka di tab browser, bukan di dalam notebook |

### Port yang dipakai tiap notebook

| Notebook | Port |
|---|---|
| 02 | 8050 (bawaan) |
| 03 | 8080, `debug=True` |
| 04 | 8060 (app pertama), 8050 (app latihan) |
| 05 | 8070 |
| 06 | 8050 (bawaan), `jupyter_mode="external"` |
| 07 | 8080, `jupyter_mode="external"`, `debug=True` |

Dua app tidak bisa berjalan di port yang sama. Hentikan app sebelumnya (restart kernel) atau ganti nomor port.

Alamat dashboard: `http://127.0.0.1:<port>/`.

---

## 13. Error umum dan solusinya

| Gejala | Penyebab | Solusi |
|---|---|---|
| `ModuleNotFoundError: dash_mantine_components` | DMC belum terpasang | `pip install dash-mantine-components`, lalu restart kernel |
| Halaman DMC kosong atau komponen tidak muncul | `MantineProvider` belum membungkus layout, atau versi React belum diatur | Bungkus layout dengan `dmc.MantineProvider` dan panggil `_dash_renderer._set_react_version("19.2.4")` sebelum `Dash()` |
| Grafik tidak memakai tema Mantine | `dmc.add_figure_templates()` belum dipanggil | Panggil di awal notebook |
| `Address already in use` | Port sudah dipakai app lain | Restart kernel atau ganti `port=` |
| Callback tidak jalan | `id` di callback berbeda dengan `id` di layout | Samakan penulisan `id` |
| `A nonexistent object was used in an Input/Output` | Komponen dengan `id` tersebut tidak ada di layout | Periksa ejaan `id` dan pastikan komponen sudah ada di `app.layout` |
| Error jumlah nilai `return` | Jumlah `return` tidak sama dengan jumlah `Output` | Samakan jumlah dan urutan |
| `TypeError: int() argument ... NoneType` | Kotak input dikosongkan | Tambahkan `raise PreventUpdate` untuk nilai `None` atau `""` |
| Grafik kosong untuk tahun tertentu | Tahun tidak ada di data atau di luar 2010 sampai 2020 | Pakai tahun yang tersedia |
| Grafik tidak diperbarui saat digeser | `updatemode="mouseup"` pada slider | Lepas tombol mouse, callback baru berjalan |
| `FileNotFoundError` saat `write_html` | Folder `../outputs/` belum ada | Buat folder `outputs/` |
| File HTML grafik tidak menampilkan apa pun saat offline | `include_plotlyjs="cdn"` butuh internet | Sambungkan internet, atau pakai `include_plotlyjs=True` |
| Label bulan tampil sebagai angka | `tickvals` dan `ticktext` belum diatur | Pakai `update_xaxes(tickmode="array", ...)` |
| Garis rata-rata tampak patah | Ada bulan tanpa data untuk maskapai tertentu | Wajar, data bulan itu memang kosong |

---

## 14. Glosarium

| Istilah | Arti singkat |
|---|---|
| **Plotly** | Library grafik interaktif |
| **graph_objects** | API Plotly tingkat rendah dengan kontrol penuh |
| **express** | API Plotly tingkat tinggi dengan sintaks ringkas |
| **Figure** | Objek yang menampung seluruh isi grafik |
| **trace** | Satu seri data di dalam figure |
| **Dash** | Framework Python untuk membuat dashboard web |
| **layout** | Susunan komponen yang tampil di halaman |
| **callback** | Fungsi yang berjalan otomatis saat input berubah |
| **Input / Output** | Komponen pemicu dan komponen yang diperbarui oleh callback |
| **component_id** | Nama unik komponen (`id`) |
| **component_property** | Properti komponen yang dibaca atau diubah (`value`, `figure`) |
| **PreventUpdate** | Exception untuk membatalkan pembaruan output |
| **dcc** | Dash Core Components, komponen interaktif seperti `Graph` dan `Input` |
| **html** | Dash HTML Components, pembungkus tag HTML |
| **DMC** | Dash Mantine Components, komponen UI modern |
| **MantineProvider** | Pembungkus yang menyediakan tema Mantine |
| **Grid / GridCol** | Tata letak 12 kolom |
| **span** | Lebar kolom dalam grid (1 sampai 12) |
| **template** | Tema tampilan grafik Plotly |
| **hovertemplate** | Format teks tooltip |
| **bubble chart** | Scatter plot dengan ukuran titik sebagai variabel ketiga |
| **sunburst** | Grafik hierarki berbentuk cincin berlapis |
| **DistanceGroup** | Kelompok jarak penerbangan, interval 250 mil |
| **NAS** | National Air System, sistem penerbangan nasional |
| **Reporting_Airline** | Maskapai yang melaporkan penerbangan |