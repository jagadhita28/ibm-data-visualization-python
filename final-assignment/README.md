# Final Assignment: Data Visualization with Python

Analisis visual aktivitas kebakaran hutan di Australia dan penjualan otomotif pada masa resesi, dilengkapi tiga dashboard interaktif berbasis Plotly Dash dan Dash Mantine Components.

Folder ini merupakan tugas akhir (final assignment) dari kursus **IBM Data Visualization with Python** dan menjadi bagian dari repositori `ibm-data-visualization-python`.

---

## Ringkasan

| Aspek | Keterangan |
|---|---|
| Tujuan | Menerapkan visualisasi statis, peta interaktif, dan dashboard untuk menjawab pertanyaan analitis pada dua dataset |
| Dataset | Historical Wildfires (Australia, 2005-2020) dan Automobile Sales (1980-2023) |
| Bahasa dan pustaka | Python 3.12, pandas, numpy, matplotlib, seaborn, folium, plotly, dash, dash-mantine-components |
| Keluaran | 5 notebook, 1 skrip dashboard, 21 gambar PNG, 2 peta HTML interaktif |
| Jenis proyek | Latihan terstruktur dengan pertanyaan yang sudah ditentukan kursus, bukan studi dengan masalah bisnis nyata |

---

## Struktur Folder

Struktur mengikuti pola modul lain pada repositori. Notebook menyimpan gambar ke `../outputs/`, sehingga folder `notebooks/` dan `outputs/` harus berada sejajar.

```text
final-assignment/
├── notebooks/
│   ├── 01_analyzing_wildfire_activities_australia.ipynb
│   ├── 02_dashboard_wildfire_activities_australia_dcc_html.ipynb
│   ├── 03_dashboard_wildfire_activities_australia_dcc_dmc.ipynb
│   ├── 04_analyzing_automobile_sales.ipynb
│   ├── 05_dashboard_automobile_sales.ipynb
│   └── 05_dashboard_automobile_sales.py
├── outputs/
│   └── (21 PNG dan 2 HTML, daftar lengkap pada bagian Daftar Output)
├── README.md
└── cheatsheets.md
```

---

## Dataset

### 1. Historical Wildfires (Australia)

| Atribut | Nilai |
|---|---|
| Ukuran | 26.406 baris dan 10 kolom |
| Periode | 2005 sampai 2020 |
| Wilayah | 7 wilayah: NSW, NT, QL, SA, TA, VI, WA |
| Sumber asal | NASA FIRMS (MCD14DL), dihosting oleh IBM Skills Network untuk kursus |
| Kolom utama | `Estimated_fire_area`, `Mean_estimated_fire_brightness`, `Mean_estimated_fire_radiative_power`, `Mean_confidence`, `Count` |

Catatan kualitas data: kolom `Std_confidence` dan `Var_confidence` hanya terisi pada 24.199 dari 26.406 baris, sehingga 2.207 baris kosong. Kedua kolom ini tidak dipakai pada analisis.

### 2. Automobile Sales

| Atribut | Nilai |
|---|---|
| Ukuran | 2.112 baris dan 15 kolom |
| Periode | 1980 sampai 2023 |
| Perusahaan fiktif | XYZAutomotives |
| Tipe kendaraan | Superminicar, Smallfamilycar, Mediumfamilycar, Executivecar, Sports |
| Kolom utama | `Recession`, `Automobile_Sales`, `GDP`, `unemployment_rate`, `Consumer_Confidence`, `Seasonality_Weight`, `Price`, `Advertising_Expenditure`, `Vehicle_Type`, `City` |

Baris pada masa resesi berjumlah 474 dari 2.112 baris (22,4%). Angka ini diturunkan dari rata-rata kolom `Recession` sebesar 0,2244 pada keluaran `df.describe()`. Selisih jumlah baris ini penting saat membandingkan total antar periode (lihat bagian Keterbatasan).

---

## Isi Notebook

| No | Notebook | Isi | Pustaka utama |
|---|---|---|---|
| 01 | `01_analyzing_wildfire_activities_australia` | 9 tugas analisis: tren luas area kebakaran, kecerahan api per wilayah, porsi piksel, histogram, regresi, peta marker | pandas, matplotlib, seaborn, folium |
| 02 | `02_dashboard_wildfire_activities_australia_dcc_html` | Dashboard wildfire dengan komponen Dash standar (`dcc` dan `html`) | dash, plotly |
| 03 | `03_dashboard_wildfire_activities_australia_dcc_dmc` | Dashboard wildfire yang sama dengan tampilan Dash Mantine Components dan layout grid responsif | dash, dash-mantine-components, plotly |
| 04 | `04_analyzing_automobile_sales` | 10 tugas analisis penjualan otomotif pada masa resesi dan non-resesi, termasuk choropleth | pandas, matplotlib, seaborn, folium |
| 05 | `05_dashboard_automobile_sales` (`.ipynb` dan `.py`) | Dashboard dengan dua jenis laporan: Yearly Statistics dan Recession Period Statistics, masing-masing 4 grafik | dash, plotly |

Notebook 02 dan 03 menghasilkan tampilan yang sama dengan komponen berbeda. Perbandingan keduanya berguna untuk melihat perbedaan API antara komponen bawaan Dash dan Mantine.

---

## Ringkasan Temuan

Seluruh temuan bersifat deskriptif dan berasal dari inspeksi visual serta agregasi sederhana. Tidak ada uji statistik atau model kausal pada proyek ini.

### Kebakaran Hutan Australia

- Rata-rata luas area kebakaran tahunan tertinggi terjadi pada 2011 (266,94 km2) dan 2012 (265,53 km2). Tahun terendah adalah 2010 (62,43 km2).
- Rata-rata kecerahan api tertinggi tercatat di Western Australia (324,14 K) dan terendah di Tasmania (313,37 K). Selisih antar wilayah relatif kecil, sekitar 11 K.
- Porsi total piksel dugaan kebakaran vegetasi terbesar berada di Northern Territory (34,1%), Western Australia (32,4%), dan Queensland (22,1%). Ketiganya menyumbang sekitar 88,6% dari 1.902.798 piksel. Tasmania hanya 0,6%.

### Penjualan Otomotif pada Masa Resesi

Temuan berikut mengikuti kesimpulan pada notebook 04 dan belum diuji secara statistik.

- Penjualan rata-rata turun tajam pada masa resesi. Tipe Executive Car dan Sports Car terdampak paling besar.
- GDP cenderung lebih rendah dan lebih fluktuatif pada periode resesi.
- Pola musiman menunjukkan lonjakan penjualan pada April dan Desember pada periode non-resesi.
- Pada masa resesi, kepercayaan konsumen yang lebih tinggi tampak sejalan dengan penjualan yang lebih tinggi, sedangkan harga yang lebih tinggi tampak sejalan dengan penjualan yang lebih rendah.
- Belanja iklan pada masa resesi lebih banyak diarahkan ke tipe kendaraan berharga rendah.
- Penjualan menurun seiring naiknya tingkat pengangguran, dengan penurunan tajam di atas 3%.
- Choropleth menempatkan California sebagai wilayah dengan penjualan tertinggi dan Georgia sebagai yang terendah selama resesi.
- Hubungan iklan dan penjualan pada periode non-resesi tidak konsisten. Contohnya, 1995 mencatat rata-rata penjualan 7.429,66 dengan belanja iklan 2.909,66, sedangkan 1998 mencatat penjualan 3.826,94 dengan belanja iklan 3.832,00.

---

## Dashboard

### Wildfire Dashboard (notebook 02 dan 03)

- Kontrol: pilihan wilayah (radio) dan tahun (dropdown atau select).
- Keluaran: pie chart rata-rata luas area kebakaran per bulan dan bar chart rata-rata jumlah piksel per bulan untuk wilayah dan tahun terpilih.
- Versi 03 memakai `dmc.Grid` dengan dua kolom pada layar lebar dan satu kolom pada layar sempit, serta template Plotly `mantine_light`.
- Versi 03 berjalan pada port 8060.

### Automobile Sales Statistics Dashboard (notebook 05)

- Kontrol: dropdown jenis laporan dan dropdown tahun. Dropdown tahun hanya aktif saat Yearly Statistics dipilih.
- Yearly Statistics: rata-rata penjualan seluruh periode, penjualan bulanan pada tahun terpilih, rata-rata penjualan per tipe kendaraan, dan porsi belanja iklan per tipe kendaraan.
- Recession Period Statistics: rata-rata penjualan per tahun selama resesi, rata-rata penjualan per tipe kendaraan, porsi belanja iklan per tipe kendaraan, dan pengaruh tingkat pengangguran terhadap penjualan.
- Tangkapan layar tersedia pada `outputs/YearlyReportgraphs.png` dan `outputs/RecessionReportgraphs.png`.

---

## Daftar Output

### Wildfire (dari notebook 01)

| Berkas | Isi |
|---|---|
| `line-estimated-fire-area-year.png` | Rata-rata luas area kebakaran per tahun |
| `line-estimated-fire-area-year-month.png` | Rata-rata luas area kebakaran per tahun dan bulan |
| `bar-dist-mean-fire-brightness-regions.png` | Rata-rata kecerahan api per wilayah |
| `pie-percentage-presumed-vegetation-fires-regions.png` | Porsi piksel kebakaran vegetasi per wilayah (dengan persentase pada irisan) |
| `histogram-legend-dist-mean-fire-brightness-regions.png` | Pie chart yang sama dengan persentase dipindahkan ke legenda |
| `histogram-mean-estimated-fire-brightness.png` | Histogram rata-rata kecerahan api |
| `histogram-hue-mean-estimated-fire-brightness.png` | Histogram kecerahan api dengan pewarnaan per wilayah |
| `histogram-huestack-mean-estimated-fire-brightness.png` | Histogram bertumpuk per wilayah |
| `scatter-mean-estimated-fire-radiative-vs-confidence.png` | Regresi daya radiasi api terhadap tingkat kepercayaan |
| `australia_wildfires_regions_marker_cluster_map.html` | Peta interaktif Australia dengan marker per wilayah |

### Automobile Sales (dari notebook 04 dan 05)

| Berkas | Isi |
|---|---|
| `line_plot_automobile_sales_vs_add_expend.png` | Penjualan dan belanja iklan pada non-resesi (sumbu ganda) |
| `bar_automobile_sales_recession_non_rec.png` | Rata-rata penjualan resesi dan non-resesi |
| `bar_sales_vehicletype_recession_non_rec.png` | Rata-rata penjualan per tipe kendaraan pada kedua periode |
| `compare_gdp_during_recession_non_rec_period.png` | Perbandingan GDP dengan dua subplot |
| `seasonality_impact_on_automobiles_sales.png` | Bubble plot pengaruh musiman |
| `consumer_confi_automobile_sales_recession.png` | Kepercayaan konsumen terhadap penjualan saat resesi |
| `vehicle_price_automobile_sales_recession.png` | Harga kendaraan terhadap penjualan saat resesi |
| `pie_advertising_expend_recession_non_rec.png` | Porsi belanja iklan resesi dan non-resesi |
| `pie_vehicle_type_adv_expend_recession.png` | Porsi belanja iklan per tipe kendaraan saat resesi |
| `effect_of_unemployment_rate_on_vehicle_types_n_sales.png` | Pengaruh pengangguran terhadap penjualan per tipe |
| `automobiles_sales_recession_by_city_map.html` | Choropleth penjualan saat resesi |
| `YearlyReportgraphs.png` | Tangkapan layar dashboard, laporan tahunan |
| `RecessionReportgraphs.png` | Tangkapan layar dashboard, laporan resesi |

---

## Cara Menjalankan

### 1. Menyiapkan lingkungan

```bash
git clone https://github.com/jagadhita28/ibm-data-visualization-python.git
cd ibm-data-visualization-python/final-assignment

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install pandas numpy matplotlib seaborn folium plotly dash dash-mantine-components jupyter
```

Versi yang dipakai pada penyusunan dokumen ini diperiksa pada 21 Desember 2026 melalui `pip`: dash 4.5.2, dash-mantine-components 3.1.0, plotly 7.2.0, folium 1.0.0, seaborn 0.13.2, pandas 3.0.6, matplotlib 3.11.2, numpy 2.5.4. Notebook dijalankan dengan Python 3.12.10 dan keluaran `info()` menunjukkan pandas generasi 3.x. Versi pasti pada mesin penulis perlu dikunci dengan `pip freeze > requirements.txt` agar hasil dapat direproduksi.

### 2. Menjalankan notebook

```bash
cd notebooks
jupyter lab
```

Jalankan notebook 01 dan 04 lebih dulu karena keduanya menyimpan gambar dan peta ke `../outputs/`.

### 3. Menjalankan dashboard

```bash
cd notebooks
python 05_dashboard_automobile_sales.py
```

Dashboard dapat dibuka pada `http://127.0.0.1:8050`. Untuk dashboard wildfire, ekspor notebook 02 atau 03 menjadi skrip `.py` atau jalankan selnya dari Jupyter. Versi Mantine (03) memakai port 8060.

Kedua dataset dibaca langsung dari URL yang dihosting IBM Skills Network, sehingga koneksi internet diperlukan saat dijalankan.

---

## Keterbatasan dan Masalah yang Diketahui

Bagian ini mencatat hal-hal yang perlu diperhatikan pembaca dan perlu dibereskan sebelum repositori dipublikasikan sebagai portofolio.

**Masalah pada kode**

1. `05_dashboard_automobile_sales.py` dan sel TASK 2.6 pada notebook 05 memiliki tiga cacat pada cabang Recession Period Statistics:
   - Grafik pertama memakai `y="Automobiles_Sales"` (ada huruf "s" berlebih). Kolom tersebut tidak ada, sehingga Plotly melempar `ValueError` dan seluruh laporan resesi gagal tampil.
   - Blok `return` memakai `R_chart2` dua kali dan tidak menyertakan `R_chart4` (grafik pengaruh pengangguran).
   - Grafik "Total Monthly Automobile Sales" pada laporan tahunan memakai `.mean()`, padahal judulnya menyebut total. Agregasi yang sesuai adalah `.sum()`.
2. Dropdown tahun dan catatan skenario menyebut rentang 1980-2013, sedangkan data berakhir pada 2023 dan dropdown berisi 1980 sampai 2023.
3. Fungsi callback tidak mengembalikan nilai bila jenis laporan sudah dipilih tetapi tahun belum. Nilai `None` yang dikembalikan aman, tetapi tidak memberi umpan balik kepada pengguna.

**Masalah interpretasi**

1. Kesimpulan pada TASK 1.10 menulis penjualan sebagai "USD". Kolom `Automobile_Sales` berisi jumlah kendaraan terjual, bukan nilai uang. Selain itu, kolom `City` dipetakan ke nama negara bagian AS, sehingga sebutan "kota" pada kesimpulan kurang tepat.
2. Perbandingan total belanja iklan pada TASK 1.7 (1.050.915,6 saat resesi dan 5.031.103,0 saat non-resesi) tidak setara karena jumlah barisnya berbeda (474 dan 1.638 baris). Rata-rata per baris adalah sekitar 2.217 untuk resesi dan 3.072 untuk non-resesi. Selisihnya tetap ada, tetapi jauh lebih kecil daripada selisih total.
3. Seluruh kesimpulan hubungan antar variabel berasal dari pembacaan grafik. Koefisien korelasi, uji hipotesis, dan kontrol terhadap variabel pengganggu belum dihitung. Data otomotif pada kursus ini juga bersifat sintetis (kolom `Consumer_Confidence` dideskripsikan sebagai indeks sintetis), sehingga temuannya tidak dapat digeneralisasi ke pasar nyata.

**Masalah penamaan berkas**

- `histogram-legend-dist-mean-fire-brightness-regions.png` sebenarnya berisi pie chart.
- `scatter-mean-estimated-fire-radiative-vs-confidence.png` berisi regplot (sebaran dengan garis regresi).
- `australia_wildfires_regions_marker_cluster_map.html` memakai `CircleMarker`, bukan `MarkerCluster`.
- Pola penamaan campuran antara tanda hubung dan garis bawah, serta campuran bahasa Inggris dan Indonesia.

---

## Pengembangan Lanjutan

- Memisahkan dashboard menjadi modul `data.py`, `figures.py`, `layout.py`, dan `callbacks.py` agar mudah dirawat.
- Menambahkan koefisien korelasi dan interval kepercayaan pada analisis hubungan iklan, kepercayaan konsumen, harga, dan penjualan.
- Mengganti agregasi total dengan rata-rata per periode saat membandingkan resesi dan non-resesi.
- Menambahkan `requirements.txt` dengan versi terkunci dan penyimpanan salinan lokal dataset agar proyek dapat dijalankan tanpa bergantung pada URL eksternal.
- Mengubah dashboard otomotif menjadi versi Dash Mantine Components agar konsisten dengan notebook 03.

---

## Atribusi

- Struktur tugas, teks soal, dan dataset berasal dari kursus **Data Visualization with Python** oleh IBM melalui IBM Skills Network. Kode, interpretasi, dan penyesuaian pada repositori ini ditulis sendiri oleh penulis.
- Data kebakaran hutan bersumber dari NASA FIRMS sebagaimana disebut pada deskripsi dataset di notebook 01.
- Ketentuan lisensi untuk materi kursus dan dataset yang dihosting IBM belum terverifikasi. Periksa syarat penggunaannya sebelum repositori dipublikasikan atau dipakai di luar keperluan belajar.

---

## Penulis

**Jagad**