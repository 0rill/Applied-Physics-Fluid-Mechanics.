# Applied Physics — Fluid Mechanics

Diagnosis Penyumbatan Ganda pada Sistem Dua Tangki Terhubung Menggunakan Estimator Neraca Massa Integral dan Instrumentasi Virtual Arduino.

Studi simulasi Python (RK45), Arduino Wokwi, GNUplot, dan validasi numerik. Tidak ada pengujian perangkat fisik. Gambar rancangan hardware tidak disertakan.

## Reproduksi
Jalankan perintah dari folder utama repository:

```sh
python -m pip install numpy scipy
python simulation.py
gnuplot plots.gp
python validate_wokwi.py
```

`simulation.py` meregenerasi CSV referensi dan `arduino/replay.h`. Untuk validasi, simpan log Serial Monitor aktual sebagai `wokwi_log.txt`. Hasil validasi penuh yang dilaporkan penulis berasal dari screenshot terminal: 361/361 sampel, 331 pasangan numerik valid, RMSE alpha 3.15569301e-7 dan beta 3.19462975e-7, kesesuaian kelas 100% termasuk inisialisasi. Log mentah lengkap belum tersedia untuk audit ulang. Semua hasil adalah simulasi, bukan validasi fisik.

## Status unggahan
Kode dan data ringkasan yang tersedia di repository ini merupakan bagian dari proyek penelitian. PDF paper, grafik asli, dokumentasi Wokwi, serta berkas LaTeX lengkap tersedia pada paket Overleaf final terpisah; unggah isi paket tersebut untuk melengkapi repository. Jangan sertakan gambar rancangan hardware.
