# AntriKlinik

Aplikasi pengatur antrean pasien berprioritas di klinik kampus.
Proyek Akhir Dasar-Dasar Pemrograman, STT Terpadu Nurul Fikri (Kelompok 11 - LogicCare, kelas TI01).

**Tautan aplikasi:** https://GANTI-DENGAN-LINK-APLIKASI.streamlit.app

## Deskripsi

Pasien yang datang langsung ke klinik kampus sering tidak tahu gilirannya, dan petugas sulit mendahulukan lansia, ibu hamil, atau penyandang disabilitas. AntriKlinik memberi nomor antrean, posisi, dan estimasi waktu tunggu, serta memanggil pasien berprioritas lebih dulu.

## Fitur

1. **Ambil nomor**: input nama, layanan, dan kategori; keluar nomor dan posisi.
2. **Panggil berikutnya**: pasien prioritas dipanggil lebih dulu, lalu sesuai urutan datang.
3. **Estimasi tunggu**: jumlah pasien di depan dikali rata-rata durasi layanan.
4. **Daftar dan rekap**: tabel antrean dan jumlah pendaftar per layanan.
5. **Lewati nomor**: nomor yang tidak hadir dihapus dari antrean.

## Cara Pakai

1. Buka tautan aplikasi.
2. Isi nama, pilih layanan dan kategori, lalu klik **Ambil Nomor**.
3. Petugas klik **Panggil Berikutnya** untuk memanggil pasien, atau isi nomor lalu klik **Lewati Nomor** bila pasien tidak hadir.
4. Daftar antrean dan rekap tampil di bagian bawah halaman.

## Menjalankan di Komputer Sendiri

```
pip install -r requirements.txt
python -m streamlit run app.py
```

## Struktur Repositori

```
app.py            # antarmuka Streamlit
logika.py         # class dan fungsi (Pasien, PasienPrioritas, Antrean, dst.)
requirements.txt  # streamlit
README.md
```

## Konsep DDP yang Dipakai

| Konsep | Penerapan |
|---|---|
| Variabel, tipe data, operator | Hitung estimasi tunggu |
| Percabangan | Validasi input, penentuan prioritas |
| Perulangan | Menampilkan daftar dan merekap pasien |
| List dan dictionary | Antrean sebagai list, baris tabel dan rekap sebagai dictionary |
| Fungsi | `validasi_input()`, `hitung_estimasi()`, `tampilkan_antrean()`, `rekap_statistik()` |
| Modul | `app.py` terpisah dari `logika.py` |
| Class dan objek | `Pasien`, `Antrean` |
| Inheritance | `PasienPrioritas` turunan `Pasien` |

## Pembagian Tugas

| Anggota | Peran | Bagian |
|---|---|---|
| Akmal Haikal Rapi | Analis dan Perancang | Flowchart, pseudocode, `validasi_input()`, `hitung_estimasi()` |
| Ahmad Reza Siregar | Pengembang Logika | Class `Pasien`, `PasienPrioritas`, `Antrean` |
| Seftia Aziza Eliana | Pengembang Antarmuka dan Deploy | `app.py`, `tampilkan_antrean()`, GitHub, deploy |
| Devina Nursiti Hodijah | Penguji dan Dokumentasi | Kasus uji, README, slide, `rekap_statistik()` |

## Penggunaan AI

Asisten AI (Claude) digunakan untuk membantu memahami konsep Streamlit, menyusun kerangka awal `app.py`, dan mencari penyebab error saat deploy. Seluruh kode sudah dipahami dan dapat dijelaskan oleh anggota kelompok.

## Referensi

1. S. N. Aini dan R. Kurniawan R., "Sistem Antrian Pasien Berbasis Web Dengan Algoritma Circular Queue Pada Klinik Pratama Rawat Inap Ar-Razi," CESS, vol. 10, no. 2, 2025. https://doi.org/10.24114/cess.v10i2.67447
2. E. P. Ningrum dkk., "Analisis Sistem Antrian Online Kunjungan Pasien Rawat Jalan Terhadap Database System Pada Rumah Sakit Ananda Bekasi Berbasis Web," Jurnal Kajian Ilmiah, vol. 26, no. 1, 2026.
3. Streamlit Docs, "Add statefulness to apps." https://docs.streamlit.io/develop/concepts/architecture/session-state
4. Python Software Foundation, "9. Classes," The Python Tutorial. https://docs.python.org/3/tutorial/classes.html
