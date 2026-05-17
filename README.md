# Tugas 6 — Dashboard Visualisasi Data

Nama : Muhammad Rendi Maulana
NIM : F1D02310081


## Dataset
**Supermarket Sales Dataset**  
Sumber: https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales

Letakkan file CSV hasil download dengan nama `supermarket_sales.csv` di folder `data/`.

## Penjelasan Kolom Utama

| Kolom         | Keterangan                                      |
|---------------|-------------------------------------------------|
| Invoice ID    | ID unik setiap transaksi                        |
| Branch        | Cabang toko: A (Yangon), B (Mandalay), C (Naypyitaw) |
| City          | Kota lokasi cabang                              |
| Customer type | Jenis pelanggan: Member atau Normal             |
| Gender        | Jenis kelamin pembeli                           |
| Product line  | Kategori produk (6 kategori)                    |
| Unit price    | Harga satuan produk (USD)                       |
| Quantity      | Jumlah unit yang dibeli                         |
| Tax 5%        | Pajak 5% dari total pembelian                   |
| Total         | Total pembayaran termasuk pajak                 |
| Date          | Tanggal transaksi (Jan–Mar 2019)                |
| Time          | Jam transaksi                                   |
| Payment       | Metode bayar: Cash, Ewallet, Credit card        |
| cogs          | Cost of goods sold (biaya produk)               |
| gross income  | Pendapatan kotor toko                           |
| Rating        | Rating kepuasan pelanggan (skala 1–10)          |

## Cara Menjalankan

```bash
python main.py
```
## Fitur Dashboard

- **Tabel data mentah** dengan 12 kolom terpilih
- **6 jenis chart** yang bisa dipilih secara interaktif (bar, pie, line, scatter, histogram)
- **2 chart ditampilkan sekaligus** dengan tipe berbeda
- **Filter** berdasarkan Branch, City, Customer type, Gender, Product line, Payment
- **Ringkasan statistik** (total transaksi, pendapatan, rata-rata, dll)
- **Export chart** ke PNG
- **Tombol Refresh** untuk memuat ulang data

## tampilan
![tampilan](image.png)