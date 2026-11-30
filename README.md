
# Laporan Hasil API Automation Testing - Airport Gap API

## 1. Hasil Eksekusi Pengujian

Pengujian API Automation dilakukan menggunakan Pytest dengan perintah:

```bash
pytest -v -s --alluredir=allure-results
```

Berdasarkan hasil eksekusi, diperoleh sebanyak 25 test case yang berhasil dijalankan dengan rincian berikut:

| Keterangan | Jumlah |
|---|---:|
| Total Test Case | 25 |
| Passed | 25 |
| Failed | 0 |
| Skipped | 0 |
| Durasi Pengujian | 51.52 detik |

**Persentase keberhasilan pengujian: 100%.**

Seluruh test case berhasil dijalankan tanpa adanya kegagalan maupun test case yang dilewati.

## 2. Hasil Pengujian Setiap Endpoint

Pengujian dilakukan terhadap 10 endpoint Airport Gap API dengan skenario Positive Testing dan Negative Testing.

| No. | Endpoint | Skenario Pengujian | Expected Status Code | Actual Status Code | Hasil |
|---|---|---|---|---|---|
| 1 | GET `/airports` | Mengambil seluruh data bandara | 200 | 200 | Passed |
|  |  | Simulasi server error | 500 | 500 | Passed |
| 2 | GET `/airports/:id` | Mengambil detail bandara | 200 | 200 | Passed |
|  |  | Menggunakan ID tidak valid | 404 | 404 | Passed |
| 3 | POST `/airports/distance` | Menghitung jarak dua bandara | 200 | 200 | Passed |
|  |  | Parameter bandara tidak lengkap | 422 | 422 | Passed |
| 4 | POST `/tokens` | Login dengan kredensial valid | 200 | 200 | Passed |
|  |  | Login tanpa email | 401 | 401 | Passed |
|  |  | Login dengan kredensial tidak valid | 401 | 401 | Passed |
| 5 | GET `/favorites` | Mengambil seluruh data favorit | 200 | 200 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |
| 6 | GET `/favorites/:id` | Mengambil detail favorit | 200 | 200 | Passed |
|  |  | Menggunakan ID tidak valid | 404 | 404 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |
| 7 | POST `/favorites` | Menambahkan bandara ke favorit | 201 | 201 | Passed |
|  |  | Tanpa airport ID | 422 | 422 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |
| 8 | PATCH `/favorites/:id` | Memperbarui catatan favorit | 200 | 200 | Passed |
|  |  | Menggunakan ID tidak valid | 404 | 404 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |
| 9 | DELETE `/favorites/:id` | Menghapus data favorit | 204 | 204 | Passed |
|  |  | Menggunakan ID tidak valid | 404 | 404 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |
| 10 | DELETE `/favorites/clear_all` | Menghapus seluruh data favorit | 204 | 204 | Passed |
|  |  | Mengakses tanpa token | 401 | 401 | Passed |

## 3. Hasil Pembuatan Allure Report

Setelah seluruh test case selesai dijalankan, hasil pengujian disimpan ke dalam direktori `allure-results`.

Pembuatan laporan HTML dilakukan menggunakan perintah:

```bash
allure generate allure-results --clean -o allure-report
```

Selanjutnya, laporan dibuka menggunakan perintah:

```bash
allure open allure-report
```

Perintah tersebut berhasil dijalankan dan Allure Report dapat diakses melalui browser menggunakan alamat lokal yang dihasilkan oleh Allure.

### Dokumentasi Allure Report

**Allure Report Overview**

![Allure Report Overview](screenshots/allure-overview.png)

**Allure Test Results**

![Allure Test Results](screenshots/allure-test-results.png)

Allure Report digunakan untuk menampilkan hasil pengujian secara lebih terstruktur, termasuk status setiap test case, durasi pengujian, dan detail hasil eksekusi.

## 4. Kesimpulan

Berdasarkan hasil pengujian API Automation terhadap 10 endpoint Airport Gap API, diperoleh 25 test case dengan seluruh pengujian berhasil dijalankan atau 100% Passed.
