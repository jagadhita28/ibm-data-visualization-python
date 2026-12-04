# Module 4: Dashboards dengan Plotly dan Dash

Bagian dari repositori `ibm-data-visualization-python`, folder `module-4-dashboards-plotly-dash`. Modul ini membahas pembuatan grafik interaktif dengan **Plotly**, lalu menyusunnya menjadi dashboard web dengan **Dash**. Seluruh latihan memakai dataset kinerja ketepatan waktu maskapai penerbangan Amerika Serikat.

Tujuh notebook disusun bertahap, dari grafik tunggal sampai dashboard berisi lima grafik dengan dua input. Dua gaya tampilan dibandingkan di setiap tahap: **`html` + `dcc`** (komponen bawaan Dash) dan **Dash Mantine Components (DMC)**.

Dokumen pendamping:

- [`cheatsheet.md`](./cheatsheet.md): contekan kode, tabel parameter, pola dashboard, dan daftar error umum.
- `README.md` (file ini): penjelasan proyek, dataset, cara menjalankan, dan isi tiap notebook.

---

## Daftar Isi

1. [Gambaran umum](#1-gambaran-umum)
2. [Tujuan pembelajaran](#2-tujuan-pembelajaran)
3. [Struktur proyek](#3-struktur-proyek)
4. [Dataset](#4-dataset)
5. [Instalasi](#5-instalasi)
6. [Cara menjalankan](#6-cara-menjalankan)
7. [Notebook 01: Basic Plotly Charts](#7-notebook-01-basic-plotly-charts)
8. [Notebook 02: Dash Basics dengan HTML dan Core Components](#8-notebook-02-dash-basics-dengan-html-dan-core-components)
9. [Notebook 03: Dash Core dengan Mantine Components](#9-notebook-03-dash-core-dengan-mantine-components)
10. [Notebook 04: Callback dengan DCC dan HTML](#10-notebook-04-callback-dengan-dcc-dan-html)
11. [Notebook 05: Callback dengan DCC dan Mantine](#11-notebook-05-callback-dengan-dcc-dan-mantine)
12. [Notebook 06: Dashboard Flight Delay (DCC dan HTML)](#12-notebook-06-dashboard-flight-delay-dcc-dan-html)
13. [Notebook 07: Dashboard Flight Delay (DCC dan Mantine)](#13-notebook-07-dashboard-flight-delay-dcc-dan-mantine)
14. [Perbandingan html + dcc dan DMC](#14-perbandingan-html--dcc-dan-dmc)
15. [File output](#15-file-output)
16. [Temuan dari data](#16-temuan-dari-data)
17. [Catatan teknis](#17-catatan-teknis)
18. [Troubleshooting](#18-troubleshooting)
19. [Referensi dan kredit](#19-referensi-dan-kredit)

---

## 1. Gambaran umum

| No | Notebook | Fokus | Hasil |
|---|---|---|---|
| 01 | `01_basic_plotly_charts` | Tujuh jenis grafik Plotly, dari contoh sederhana sampai data airline | 14 file HTML di `outputs/` |
| 02 | `02_dash_basics_html_core_components` | Dashboard Dash statis dengan `html` dan `dcc` | App di port 8050 |
| 03 | `03_dash_core_mantine_components` | Dashboard statis dengan DMC | App di port 8080 |
| 04 | `04_dcc_html_user_input_callbacks` | Input tahun dan callback (`html` + `dcc`) | App di port 8060 dan 8050 |
| 05 | `05_dcc_mantine_user_input_callbacks` | Input tahun dan callback (DMC), dua grafik | App di port 8070 |
| 06 | `06_flight_delay_time_statistics_dashboard_dcc_html` | Dashboard 5 grafik penundaan penerbangan (`html` + `dcc`) | App di port 8050 |
| 07 | `07_flight_delay_time_statistics_dashboard_dcc_mantine` | Dashboard 5 grafik dengan input tahun dan rentang bulan (DMC) | App di port 8080 |

### Alur belajar

```
01 Grafik Plotly
      |
      v
02 Dashboard statis (html)   <->   03 Dashboard statis (DMC)
      |
      v
04 Callback satu input (html) <->  05 Callback satu input (DMC)
      |
      v
06 Dashboard lengkap (html)  <->   07 Dashboard lengkap (DMC)
```

Notebook 02 sampai 07 berpasangan. Isi logikanya sama, hanya komponen tampilannya yang berbeda.

Seluruh narasi notebook ditulis dalam bahasa Indonesia. Istilah teknis tetap memakai bahasa Inggris.

---

## 2. Tujuan pembelajaran

Setelah menyelesaikan ketujuh notebook, kamu mampu:

- [ ] Membedakan `plotly.graph_objects` dan `plotly.express`, lalu memilih yang sesuai.
- [ ] Membuat **scatter, line, bar, histogram, bubble, pie**, dan **sunburst chart**.
- [ ] Merapikan grafik: judul, label sumbu, warna, tooltip (`hovertemplate`), dan tick bulan.
- [ ] Menyimpan grafik interaktif ke file HTML dengan `write_html`.
- [ ] Menyusun layout Dash dengan `html.Div`, `html.H1`, `html.P`, dan `dcc.Graph`.
- [ ] Menyusun layout modern dengan `dmc.MantineProvider`, `dmc.Container`, `dmc.Card`, dan `dmc.Grid`.
- [ ] Menulis **callback** yang menghubungkan `Input` dengan `Output`.
- [ ] Menangani input kosong dengan `PreventUpdate`.
- [ ] Menangani beberapa `Input` dan beberapa `Output` dalam satu callback.
- [ ] Membangun dashboard lima grafik dengan filter tahun dan rentang bulan.

---

## 3. Struktur proyek

Path di dalam notebook bersifat relatif terhadap lokasi file `.ipynb`:

| Path di kode | Fungsi | Dipakai di |
|---|---|---|
| `../outputs/` | Folder penyimpanan grafik HTML | Notebook 01 |
| URL `airline_data.csv` | Sumber data airline, dibaca langsung dari internet | Notebook 01 sampai 07 |

Struktur folder yang cocok dengan path tersebut:

```
ibm-data-visualization-python/
└── module-4-dashboards-plotly-dash/
    ├── notebooks/
    │   ├── 01_basic_plotly_charts.ipynb
    │   ├── 02_dash_basics_html_core_components.ipynb
    │   ├── 03_dash_core_mantine_components.ipynb
    │   ├── 04_dcc_html_user_input_callbacks.ipynb
    │   ├── 05_dcc_mantine_user_input_callbacks.ipynb
    │   ├── 06_flight_delay_time_statistics_dashboard_dcc_html.ipynb
    │   └── 07_flight_delay_time_statistics_dashboard_dcc_mantine.ipynb
    ├── outputs/
    │   └── ... 14 file HTML dari notebook 01
    ├── cheatsheet.md
    └── README.md
```

> Nama folder `notebooks/` mengikuti pola path relatif di kode (`../outputs`). Sesuaikan kalau nama folder notebook-mu berbeda.
>
> Modul ini tidak membutuhkan file data lokal. Semua notebook membaca `airline_data.csv` dari URL.

---

## 4. Dataset

### 4.1 Airline Reporting Carrier On-Time Performance

- **Isi:** informasi penerbangan domestik AS yang dilaporkan ke Biro Statistik Transportasi Amerika Serikat (tanggal, waktu, bandara keberangkatan dan kedatangan, jumlah dan sebab keterlambatan).
- **Bentuk data yang dipakai:** 27.000 baris dan 110 kolom.
- **Sumber:** salinan dari IBM Skills Network. Pratinjau data dan glosarium ada di [halaman pratinjau data](https://dax-cdn.cdn.appdomain.cloud/dax-airline/1.0.1/data-preview/index.html).
- **URL file:**

```
https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv
```

Cara membaca:

```python
airline_data = pd.read_csv(
    URL,
    encoding="ISO-8859-1",
    dtype={"Div1Airport": str, "Div1TailNum": str, "Div2Airport": str, "Div2TailNum": str},
)
```

`encoding="ISO-8859-1"` memastikan karakter terbaca benar. `dtype` memaksa empat kolom bertipe teks agar pandas tidak memunculkan peringatan tipe campuran.

### 4.2 Kolom yang dipakai

| Kolom | Arti | Dipakai di |
|---|---|---|
| `Year` | Tahun penerbangan | Filter tahun (04 sampai 07) |
| `Month` | Bulan (1 sampai 12) | Sumbu X grafik garis, sunburst |
| `Distance` | Jarak penerbangan | Scatter (01) |
| `DistanceGroup` | Kelompok jarak, interval 250 mil | Pie (01, 02) |
| `DepTime` | Waktu keberangkatan | Scatter (01) |
| `ArrDelay` | Keterlambatan kedatangan (menit) | Line, histogram (01, 03, 04, 05) |
| `Flights` | Jumlah penerbangan (dijumlahkan per kelompok) | Bar, bubble, pie, sunburst |
| `DestState` | Kode negara bagian tujuan | Bar (01, 04, 05) |
| `DestStateName` | Nama negara bagian tujuan | Sunburst (01) |
| `Reporting_Airline` | Maskapai pelapor | Bubble (01), garis per maskapai (06, 07) |
| `CarrierDelay` | Penundaan akibat maskapai | Dashboard 06 dan 07 |
| `WeatherDelay` | Penundaan akibat cuaca | Dashboard 06 dan 07 |
| `NASDelay` | Penundaan sistem penerbangan nasional (National Air System) | Dashboard 06 dan 07 |
| `SecurityDelay` | Penundaan akibat keamanan | Dashboard 06 dan 07 |
| `LateAircraftDelay` | Penundaan akibat pesawat yang terlambat | Dashboard 06 dan 07 |

### 4.3 Sampel data

Notebook 01, 02, dan 03 mengambil **500 baris acak** agar grafik ringan dan hasilnya bisa diulang:

```python
data = airline_data.sample(n=500, random_state=42)    # bentuk (500, 110)
```

Notebook 04 sampai 07 memakai seluruh data, yang difilter berdasarkan tahun (dan bulan di notebook 07).

---

## 5. Instalasi

Notebook dijalankan dengan **Python 3.12**.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS atau Linux
source .venv/bin/activate

pip install dash dash-mantine-components plotly pandas numpy jupyterlab
```

Notebook 03, 05, dan 07 memakai `dash_mantine_components` dan mengatur versi React:

```python
dmc.add_figure_templates()
_dash_renderer._set_react_version("19.2.4")
```

Pastikan versi `dash` dan `dash-mantine-components` yang kamu pasang cocok dengan pengaturan React tersebut.

---

## 6. Cara menjalankan

1. Buat folder `outputs/` di dalam `module-4-dashboards-plotly-dash/`.
2. Jalankan Jupyter:
   ```bash
   jupyter lab
   ```
3. Buka notebook, lalu jalankan sel dari atas ke bawah. Semua notebook butuh internet untuk mengunduh dataset.
4. **Notebook 01** hanya membuat grafik. Hasilnya muncul di notebook dan tersimpan sebagai HTML di `outputs/`.
5. **Notebook 02 sampai 07** menjalankan server Dash. Dashboard tampil di dalam notebook (iframe) atau di tab browser baru, tergantung pengaturan `jupyter_mode`.

### Port yang dipakai

| Notebook | Port | Catatan |
|---|---|---|
| 02 | 8050 | Bawaan |
| 03 | 8080 | `debug=True` |
| 04 | 8060 dan 8050 | App pertama di 8060, app latihan di 8050 |
| 05 | 8070 | |
| 06 | 8050 | `jupyter_mode="external"`, tab baru |
| 07 | 8080 | `jupyter_mode="external"`, tab baru, `debug=True` |

Dua app tidak bisa memakai port yang sama pada saat bersamaan. Notebook 02, 04 (app latihan), dan 06 sama-sama memakai 8050. Notebook 03 dan 07 sama-sama memakai 8080. Hentikan app sebelumnya (restart kernel) sebelum menjalankan notebook lain di port yang sama.

Alamat dashboard: `http://127.0.0.1:<port>/`.

---

## 7. Notebook 01: Basic Plotly Charts

### Peta isi

| Bagian | Isi |
|---|---|
| Plotly libraries | Perbedaan `graph_objects` dan `express` |
| Exercise I | Tujuh grafik dengan data contoh |
| Practice Exercises II | Tujuh grafik dengan data airline |

### 7.1 Dua library Plotly

| Library | Ciri |
|---|---|
| `plotly.graph_objects` | Antarmuka tingkat rendah. Kontrol penuh atas figure, trace, dan layout |
| `plotly.express` | Pembungkus tingkat tinggi. Sintaks ringkas, grafik jadi dalam satu panggilan |

Setiap grafik bisa diarahkan kursornya untuk melihat nilai data.

### 7.2 Exercise I: tujuh grafik dengan data contoh

| No | Grafik | Contoh data | Library | File hasil |
|---|---|---|---|---|
| 1 | Scatter | Usia vs pendapatan | `graph_objects` | `plotly_scatter_plot.html` |
| 2 | Line | Penjualan sepeda Jan sampai Aug | `graph_objects` | `plotly_line_plot.html` |
| 3 | Bar | Persentase kelulusan per kelas | `express` | `plotly_bar_plot.html` |
| 4 | Histogram | Distribusi tinggi badan 200 orang | `express` | `plotly_histogram_plot.html` |
| 5 | Bubble | Statistik kejahatan tiga kota | `express` | `plotly_bubble_plot.html` |
| 6 | Pie | Pengeluaran bulanan keluarga | `express` | `plotly_pie_plot.html` |
| 7 | Sunburst | Diagram silsilah keluarga | `express` | `plotly_sunburst_charts.html` |

**Alur graph_objects:**

```python
fig = go.Figure()                                              # 1. figure kosong
fig.add_trace(go.Scatter(x=..., y=..., mode="markers",         # 2. tambah seri data
                         marker=dict(color="blue")))
fig.update_layout(title="...", xaxis_title="...", yaxis_title="...")   # 3. judul dan label
fig.write_html("../outputs/plotly_scatter_plot.html", include_plotlyjs="cdn")
fig.show()
```

**Alur express:** judul dan data diberikan sekaligus.

```python
fig = px.bar(x=grade_array, y=score_array, title="Pass Percentage of Classes")
```

**Kesimpulan di notebook:**

- Scatter: pendapatan tidak berkorelasi dengan usia.
- Line: penjualan sepeda tertinggi pada bulan Mei, lalu menurun.
- Bar: Grade 8 punya persentase kelulusan terendah dan Grade 10 tertinggi.
- Bubble: Chicago punya jumlah kejahatan tertinggi dari tiga kota.
- Pie: pengeluaran terbesar keluarga adalah sewa (Rent).
- Sunburst: **Eve** menjadi akar (lingkaran terdalam), anak-anaknya di cincin kedua, cucu-cucunya di cincin terluar.

### 7.3 Practice Exercises II: tujuh grafik dengan data airline

Data: sampel 500 baris acak dari dataset airline (`random_state=42`).

| No | Grafik | Pertanyaan | Persiapan data | File hasil |
|---|---|---|---|---|
| 1 | Scatter | Bagaimana waktu berangkat berubah menurut jarak? | Kolom `Distance` dan `DepTime` | `airline_distance_vs_departure_times_scatter_plot.html` |
| 2 | Line | Bagaimana rata-rata keterlambatan kedatangan tiap bulan? | `groupby("Month")["ArrDelay"].mean()` | `airline_month_vs_avgflightdelay_line_plot.html` |
| 3 | Bar | Berapa penerbangan ke tiap negara bagian tujuan? | `groupby("DestState")["Flights"].sum()` | `airline_total_number_of_flights_bar_chart.html` |
| 4 | Histogram | Bagaimana sebaran keterlambatan kedatangan? | `ArrDelay`, nilai kosong diisi 0 | `airline_total_number_of_flights_histogram.html` |
| 5 | Bubble | Berapa penerbangan tiap maskapai pelapor? | `groupby("Reporting_Airline")["Flights"].sum()` | `airline_total_number_of_flights_bubble_chart.html` |
| 6 | Pie | Bagaimana proporsi penerbangan menurut kelompok jarak? | `Flights` dan `DistanceGroup` | `airline_distance_group_flights_pie_chart.html` |
| 7 | Sunburst | Bagaimana hierarki bulan lalu negara bagian tujuan? | `path=["Month", "DestStateName"]` | `airline_flight_distribution_hierarchy_sunburst_chart.html` |

Detail per grafik:

- **Scatter:** penanda merah, tooltip kustom lewat `hovertemplate`.
- **Line:** garis hijau dengan `mode="lines+markers"`, tick sumbu X diatur 1 sampai 12 lewat `update_xaxes(tickmode="linear", tick0=1, dtick=1, range=[0.5, 12.5])`.
- **Histogram:** `data["ArrDelay"].fillna(0)` mengisi nilai kosong dengan 0 sebelum digambar.
- **Bubble:** `px.scatter(..., size="Flights", hover_name="Reporting_Airline", size_max=50)`.
- **Sunburst:** `path` mendefinisikan hierarki dari akar (`Month`) ke daun (`DestStateName`).

---

## 8. Notebook 02: Dash Basics dengan HTML dan Core Components

**Sasaran:** membuat dashboard yang menampilkan proporsi penerbangan berdasarkan kelompok jarak. Kelompok jarak adalah interval 250 mil. Penerbangan sejauh 500 mil masuk kelompok 2.

### Tiga komponen dashboard

| Komponen | Tag Dash |
|---|---|
| Judul aplikasi | `html.H1()` |
| Deskripsi aplikasi | `html.P()` |
| Grafik | `dcc.Graph()` |

### Alur

1. **Persiapan data:** impor library, baca data, ambil sampel 500 baris, buat pie chart dengan `px.pie`.
2. **Buat aplikasi:** `app = dash.Dash(__name__)`.
3. **Susun layout:**

```python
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

4. **Jalankan:** `app.run()`.

### Poin kunci

- Grafik dibuat **di luar** layout lalu dipasang dengan `dcc.Graph(figure=fig)`.
- Dashboard ini **statis**. Tidak ada input pengguna dan tidak ada callback.
- `style` berisi dictionary CSS untuk rata teks, warna, dan ukuran font.

---

## 9. Notebook 03: Dash Core dengan Mantine Components

Versi DMC dari notebook 02. Dashboard menampilkan grafik garis rata-rata keterlambatan kedatangan tiap bulan.

### Persiapan khusus DMC

```python
import dash_mantine_components as dmc
from dash import Dash, _dash_renderer, dcc

dmc.add_figure_templates()                      # tema Plotly "mantine_light"
_dash_renderer._set_react_version("19.2.4")     # sesuaikan versi React
```

### Grafik

```python
line_data = sample_data.groupby("Month")["ArrDelay"].mean().reset_index()

fig = px.line(
    line_data, x="Month", y="ArrDelay",
    markers=True,
    template="mantine_light",
    labels={"ArrDelay": "Average Flight Delay"},
    title="Month vs Average Flight Delay Time",
)
fig.update_xaxes(tickmode="array", tickvals=list(range(1, 13)),
                 ticktext=["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                 range=[0.5, 12.5])
```

### Layout DMC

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

| Komponen DMC | Peran |
|---|---|
| `dmc.MantineProvider` | Membungkus seluruh komponen DMC |
| `dmc.Container` | Wadah utama dengan lebar terbatas |
| `dmc.Title` | Judul (`order=1` untuk tingkat tertinggi) |
| `dmc.Text` | Paragraf deskripsi |
| `dmc.Card` | Kartu pembungkus grafik |

Dashboard dijalankan dengan `app.run(debug=True, port=8080)`.

---

## 10. Notebook 04: Callback dengan DCC dan HTML

Pertama kali dashboard **merespons input pengguna**. Pengguna mengetik tahun, lalu grafik diperbarui otomatis.

### Konsep callback

```
Input (tahun)  ->  fungsi get_graph()  ->  Output (grafik)
```

| Fungsi | Parameter | Nilai di notebook |
|---|---|---|
| `Input()` | `component_id` | `input-year` |
| | `component_property` | `value` (tahun yang diketik) |
| `Output()` | `component_id` | `line-plot` |
| | `component_property` | `figure` (isi grafik) |

### Layout

| Komponen | Detail |
|---|---|
| Judul | `html.H1`, rata tengah, warna `#503D36` |
| Input tahun | `dcc.Input(id="input-year", value="2010", type="number")` |
| Grafik | `dcc.Graph(id="line-plot")` |

### Fungsi callback

```python
@app.callback(
    Output(component_id="line-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    df = airline_data[airline_data["Year"] == int(entered_year)]
    line_data = df.groupby("Month")["ArrDelay"].mean().reset_index()
    fig = go.Figure(go.Scatter(x=line_data["Month"], y=line_data["ArrDelay"],
                               mode="lines+markers", marker=dict(color="green")))
    fig.update_layout(title="Month vs Average Flight Delay Time",
                      xaxis_title="Month", yaxis_title="Average Delay Time")
    fig.update_xaxes(tickmode="linear", tick0=1, dtick=1, range=[0.5, 12.5])
    return fig
```

### Latihan: bar chart penerbangan per negara bagian

Aplikasi kedua di notebook ini (port 8050) menampilkan total penerbangan ke tiap negara bagian tujuan untuk tahun yang dipilih.

| Bagian | Isi |
|---|---|
| Layout | Judul, input tahun (id `input-year`), grafik (id `bar-plot`) |
| Data | `df.groupby("DestState")["Flights"].sum().reset_index()` |
| Grafik | `px.bar(bar_data, x="DestState", y="Flights", title="Flights to Destination State")` |
| Callback | `get_graph_new(entered_year)` |

Setiap app memakai variabel `app = Dash()` sendiri. Jalankan sel app pertama dan app latihan di port yang berbeda.

---

## 11. Notebook 05: Callback dengan DCC dan Mantine

Versi DMC dari notebook 04, dengan **dua grafik** dari satu input.

### Perbedaan dari notebook 04

| Aspek | Notebook 04 | Notebook 05 |
|---|---|---|
| Input | `dcc.Input(type="number")` | `dmc.NumberInput(allowDecimal=False)` |
| Jumlah output | 1 grafik | 2 grafik (`line-plot` dan `bar-plot`) |
| Tata letak | Div bertumpuk | `dmc.Grid` dengan dua `dmc.GridCol` |
| Input kosong | Tidak ditangani | `raise PreventUpdate` |
| Tema grafik | Bawaan Plotly | `template="mantine_light"` |

### Layout

```python
dmc.NumberInput(id="input-year", label="Input year", value=2010,
                allowDecimal=False, size="lg", w=200, mt="xl", mb="md")

dmc.Grid(
    [
        dmc.GridCol(dmc.Card(dcc.Graph(id="line-plot"), withBorder=True, shadow="sm", p="md"),
                    span={"base": 12, "md": 6}),
        dmc.GridCol(dmc.Card(dcc.Graph(id="bar-plot"), withBorder=True, shadow="sm", p="md"),
                    span={"base": 12, "md": 6}),
    ],
    gap="md",
)
```

`span={"base": 12, "md": 6}` berarti satu kolom penuh di layar kecil dan dua grafik berdampingan di layar sedang ke atas.

### Callback dengan dua Output

```python
@app.callback(
    Output(component_id="line-plot", component_property="figure"),
    Output(component_id="bar-plot", component_property="figure"),
    Input(component_id="input-year", component_property="value"),
)
def get_graph(entered_year):
    if entered_year in (None, ""):
        raise PreventUpdate
    ...
    return fig_line, fig_bar
```

| Aturan | Penjelasan |
|---|---|
| `PreventUpdate` | Jika kotak input dikosongkan, grafik tidak diperbarui |
| Urutan `return` | Sama dengan urutan `Output` pada decorator |
| Grafik 1 | Line: rata-rata `ArrDelay` per `Month`, sumbu X diberi nama bulan |
| Grafik 2 | Bar: jumlah `Flights` per `DestState` |

Dashboard dijalankan dengan `app.run(port=8070)`.

---

## 12. Notebook 06: Dashboard Flight Delay (DCC dan HTML)

**Tema:** analisis penundaan penerbangan.

### Lima grafik

Rata-rata penundaan bulanan per maskapai pelapor untuk tahun yang dipilih:

| `id` grafik | Jenis penundaan |
|---|---|
| `carrier-plot` | Penundaan akibat maskapai |
| `weather-plot` | Penundaan akibat cuaca |
| `nas-plot` | Penundaan sistem penerbangan nasional (NAS) |
| `security-plot` | Penundaan akibat keamanan |
| `late-plot` | Penundaan akibat pesawat terlambat |

Rentang tahun yang dianjurkan: **2010 sampai 2020**.

### Komponen dashboard

| Komponen | Tag |
|---|---|
| Judul | `html.H1` |
| Input tahun | `dcc.Input` di dalam `html.Div` |
| 5 grafik dalam 3 segmen | `html.Div` dan `dcc.Graph` |

### Tiga segmen grafik

| Segmen | Isi | Gaya |
|---|---|---|
| 1 | Carrier dan Weather | `display: flex` (berdampingan) |
| 2 | NAS dan Security | `display: flex` (berdampingan) |
| 3 | Late Aircraft | `width: 65%` |

### Fungsi `compute_info`

Menerima data dan tahun, lalu mengembalikan lima dataframe rata-rata penundaan per `Month` dan `Reporting_Airline`:

```python
def compute_info(airline_data, entered_year):
    df = airline_data[airline_data["Year"] == int(entered_year)]
    avg_car = df.groupby(["Month", "Reporting_Airline"])["CarrierDelay"].mean().reset_index()
    avg_weather = df.groupby(["Month", "Reporting_Airline"])["WeatherDelay"].mean().reset_index()
    avg_NAS = df.groupby(["Month", "Reporting_Airline"])["NASDelay"].mean().reset_index()
    avg_security = df.groupby(["Month", "Reporting_Airline"])["SecurityDelay"].mean().reset_index()
    avg_late = df.groupby(["Month", "Reporting_Airline"])["LateAircraftDelay"].mean().reset_index()
    return avg_car, avg_weather, avg_NAS, avg_security, avg_late
```

### Callback

- **Input:** `input-year` (`value`).
- **Output:** lima grafik (`figure`).
- Setiap grafik berupa `px.line(..., color="Reporting_Airline")`, jadi satu garis per maskapai.
- Fungsi bantu `set_month_axis(fig)` mengganti angka bulan di sumbu X menjadi nama bulan.
- Dashboard dijalankan dengan `app.run(jupyter_mode="external")`.

---

## 13. Notebook 07: Dashboard Flight Delay (DCC dan Mantine)

Versi DMC dari notebook 06, dengan tambahan **filter rentang bulan** lewat `dmc.RangeSlider`.

### Perbedaan dari notebook 06

| Aspek | Notebook 06 | Notebook 07 |
|---|---|---|
| Wadah | `html.Div` | `dmc.MantineProvider` dan `dmc.Container` |
| Input tahun | `dcc.Input` | `dmc.NumberInput` |
| Input bulan | Tidak ada | `dmc.RangeSlider` (1 sampai 12) |
| Jumlah Input callback | 1 | 2 (tahun dan rentang bulan) |
| Tata letak grafik | Flex dan lebar persen | `dmc.Grid` dan `dmc.GridCol` |
| Input kosong | Tidak ditangani | `PreventUpdate` |
| Tampilan garis | Bawaan | `markers=True`, palet `Dark24`, legend horizontal |
| `compute_info` | `(airline_data, entered_year)` | `(airline_data, entered_year, month_range)` |

### Layout

| Bagian | Komponen |
|---|---|
| Judul | `dmc.Title("Flight Details Statistics Dashboard", order=2)` |
| Deskripsi | `dmc.Text("Search a year to view the trend graph")` |
| Input | `dmc.Group` berisi `dmc.NumberInput` dan `dmc.Box` yang memuat `dmc.RangeSlider` |
| Grafik | `dmc.Grid` dengan 5 `dmc.GridCol`, masing-masing berisi `dmc.Card` |

**Slider bulan:**

```python
dmc.RangeSlider(
    id="input-month",
    min=1, max=12, step=1, minRange=0,
    value=[1, 12],
    marks=marks_month,
    updatemode="mouseup",
)
```

`marks_month` dibuat dari daftar nama bulan, sehingga label slider berupa Jan sampai Dec. `updatemode="mouseup"` membuat callback hanya berjalan setelah tombol mouse dilepas.

### Grid dari daftar `id`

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
    gap="md", mt="xl",
)
```

Empat grafik pertama setengah lebar. Grafik kelima (`late-plot`) selebar penuh.

### Filter bulan di `compute_info`

```python
df = airline_data[
    (airline_data["Year"] == int(entered_year))
    & (airline_data["Month"].between(start_month, end_month))
]
```

### Callback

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
    ...
```

Fungsi `style_fig(fig, y_title)` menyeragamkan legend (horizontal di bawah grafik), margin, dan judul sumbu. Urutan `return` harus sama dengan urutan `Output`.

Dashboard dijalankan dengan `app.run(port=8080, jupyter_mode="external", debug=True)`.

---

## 14. Perbandingan html + dcc dan DMC

| Kebutuhan | `html` + `dcc` | DMC |
|---|---|---|
| Wadah terluar | `html.Div` | `dmc.MantineProvider` dan `dmc.Container` |
| Judul | `html.H1` dengan `style` | `dmc.Title` dengan `ta`, `c`, `order` |
| Paragraf | `html.P` | `dmc.Text` |
| Input angka | `dcc.Input(type="number")` | `dmc.NumberInput` |
| Slider | Tidak dipakai | `dmc.RangeSlider` |
| Grafik | `dcc.Graph` | `dcc.Graph` di dalam `dmc.Card` |
| Grafik berdampingan | `display: flex` | `dmc.Grid` dan `dmc.GridCol` |
| Jarak antar elemen | `html.Br()` | Properti `mb`, `mt`, `py` |
| Tema grafik | Bawaan Plotly | `template="mantine_light"` |
| Setup | Tidak ada | `add_figure_templates()` dan `_set_react_version()` |

`dcc.Graph` dan logika callback sama di kedua pendekatan.

---

## 15. File output

Notebook 01 menyimpan 14 file HTML ke folder `outputs/`. File HTML bisa dibuka langsung di browser dan tetap interaktif (zoom, hover, klik legend).

### Dari Exercise I (data contoh)

| File | Isi |
|---|---|
| `plotly_scatter_plot.html` | Usia vs pendapatan |
| `plotly_line_plot.html` | Penjualan sepeda per bulan |
| `plotly_bar_plot.html` | Persentase kelulusan per kelas |
| `plotly_histogram_plot.html` | Distribusi tinggi badan |
| `plotly_bubble_plot.html` | Statistik kejahatan tiga kota |
| `plotly_pie_plot.html` | Pengeluaran bulanan keluarga |
| `plotly_sunburst_charts.html` | Diagram silsilah keluarga |

### Dari Practice Exercises II (data airline)

| File | Isi |
|---|---|
| `airline_distance_vs_departure_times_scatter_plot.html` | Jarak vs waktu berangkat |
| `airline_month_vs_avgflightdelay_line_plot.html` | Rata-rata keterlambatan per bulan |
| `airline_total_number_of_flights_bar_chart.html` | Penerbangan per negara bagian tujuan |
| `airline_total_number_of_flights_histogram.html` | Sebaran keterlambatan kedatangan |
| `airline_total_number_of_flights_bubble_chart.html` | Penerbangan per maskapai pelapor |
| `airline_distance_group_flights_pie_chart.html` | Proporsi penerbangan per kelompok jarak |
| `airline_flight_distribution_hierarchy_sunburst_chart.html` | Hierarki bulan lalu negara bagian tujuan |

Notebook 02 sampai 07 tidak menyimpan file. Dashboard-nya berjalan sebagai server selama sel aktif.

---

## 16. Temuan dari data

Temuan berikut berasal dari **sampel 500 baris acak** (`random_state=42`) pada notebook 01:

| Grafik | Temuan |
|---|---|
| Scatter jarak vs waktu berangkat | Penerbangan jarak pendek tersebar sepanjang hari. Penerbangan jarak jauh lebih terbatas jam keberangkatannya |
| Line rata-rata keterlambatan | Bulan **Juni** punya rata-rata keterlambatan kedatangan tertinggi |
| Bar negara bagian tujuan | **CA** menerima penerbangan terbanyak (sekitar 68). Ada 8 negara bagian tujuan dengan hanya 1 penerbangan |
| Histogram keterlambatan | Sekitar 17 penerbangan terlambat 20 sampai 24 menit. Maksimal 5 penerbangan terlambat 50 sampai 54 menit |
| Bubble maskapai | Maskapai **WN** punya penerbangan terbanyak (sekitar 86) |
| Pie kelompok jarak | **Distance Group 2** punya proporsi tertinggi |
| Sunburst | Bulan menjadi akar, tiap bulan dipecah menurut negara bagian tujuan |

Karena memakai sampel, angka ini bisa berbeda jika dihitung dari seluruh 27.000 baris.

---

## 17. Catatan teknis

- **`write_html(..., include_plotlyjs="cdn")`** membuat file kecil karena plotly.js dimuat dari CDN. Butuh internet saat file dibuka.
- **Callback tanpa `PreventUpdate`** error saat kotak input dikosongkan (`int(None)`). Notebook 05 dan 07 sudah menanganinya, notebook 04 dan 06 belum.
- **Urutan `return` callback** harus sama dengan urutan `Output` pada decorator.
- **Satu `id` hanya boleh menjadi `Output` di satu callback.** Pakai `id` unik untuk tiap grafik.
- **Histogram** mengisi nilai `ArrDelay` yang kosong dengan 0. Nilai 0 dianggap tidak terlambat, jadi angkanya tidak sama dengan data mentah.
- **Notebook 04** membuat dua app (`app = Dash()` dua kali). App pertama di port 8060 dan app latihan di port 8050.
- **`jupyter_mode="external"`** membuka dashboard di tab browser baru, bukan di dalam notebook.
- **`debug=True`** memberi pesan error rinci dan reload otomatis saat kode berubah.
- **Ukuran notebook 01** besar karena grafik scatter pertama memuat `income_array` sebanyak 3.000.000 nilai, sedangkan `age_array` hanya 60. Kurangi jumlah `income_array` agar notebook dan file `plotly_scatter_plot.html` lebih ringan.
- **Notebook 06** mengunduh data dengan `dtype` berisi `Div1Airport` dan `Div1TailNum` dua kali. Kolom `Div2Airport` dan `Div2TailNum` belum ikut diatur. Notebook lain sudah mencantumkan keempat kolom.

---

## 18. Troubleshooting

Daftar lengkap error dan solusinya ada di bagian **Error umum dan solusinya** pada [`cheatsheet.md`](./cheatsheet.md). Ringkasannya:

| Masalah | Solusi cepat |
|---|---|
| `ModuleNotFoundError: dash_mantine_components` | `pip install dash-mantine-components`, lalu restart kernel |
| Halaman DMC kosong | Pastikan ada `dmc.MantineProvider` dan `_dash_renderer._set_react_version(...)` |
| `Address already in use` | Restart kernel atau ganti `port=` |
| Callback tidak jalan | Samakan `id` di callback dengan `id` di layout |
| Grafik kosong | Pakai tahun yang ada di data (2010 sampai 2020) |
| `FileNotFoundError` saat `write_html` | Buat folder `outputs/` lebih dulu |

---

## 19. Referensi dan kredit

Materi dan dataset mengikuti lab dari kursus IBM Skills Network (kode DV0101EN), dengan penyesuaian bahasa, gaya tampilan DMC, dan kode pada notebook ini.

**Dokumentasi library**

- [Plotly Python](https://plotly.com/python/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Dash](https://dash.plotly.com/)
- [Dash Mantine Components](https://www.dash-mantine-components.com/)
- [pandas](https://pandas.pydata.org/)

**Sumber data**

- [Pratinjau data dan glosarium airline](https://dax-cdn.cdn.appdomain.cloud/dax-airline/1.0.1/data-preview/index.html)