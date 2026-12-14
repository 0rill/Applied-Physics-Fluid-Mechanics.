# Applied Physics — Fluid Mechanics

Diagnosis Penyumbatan Ganda pada Sistem Dua Tangki Terhubung Menggunakan Estimator Neraca Massa Integral dan Instrumentasi Virtual Arduino.

Studi simulasi Python RK45, Arduino Wokwi, GNUplot, dan validasi numerik. Tidak ada pengujian perangkat fisik. Gambar rancangan hardware tidak disertakan.

## Reproduksi

Jalankan dari folder utama:

```sh
python -m pip install -r requirements.txt
python simulation.py
gnuplot plots.gp
```

`simulation.py` menghasilkan CSV referensi dan `arduino/replay.h`. GNUplot menulis empat PDF di `figures/`.

- Untuk Serial Monitor Wokwi, salin pasangan `arduino/monitor/sketch.ino` dan `arduino/monitor/diagram.json` ke proyek Arduino Uno.
- Untuk Serial Plotter, gunakan pasangan di `arduino/plotter/`.
- Simpan log aktual Serial Monitor sebagai `wokwi_log.txt`, kemudian jalankan `python validate_wokwi.py`.
- Uji host C++ tersedia melalui `host_test.cpp` dan `check_host.py`; hasil host dapat dibuat dengan compiler C++ dan dialihkan ke `data/host_results.csv`.

## Hasil

Empat skenario, 50 realisasi noise per skenario. Akurasi klasifikasi Python pascatransien 100% pada 36.200 sampel simulasi. Output terminal validasi Wokwi yang dilaporkan penulis menunjukkan 361/361 sampel, 331 pasangan numerik valid, RMSE alpha 3.15569301e-7 dan beta 3.19462975e-7, serta kesesuaian kelas 100% termasuk inisialisasi. Log mentah lengkap belum tersedia untuk audit ulang. Hasil adalah validasi numerik, bukan validasi pengukuran fisik.

## Status unggahan

Kode Python, skrip GNUplot, firmware Arduino (termasuk 361 sampel replay), dua mode Wokwi dan ringkasan numerik telah dimasukkan. PDF paper final, `main.tex`, CSV lengkap, empat grafik GNUplot asli, dan dokumentasi Wokwi masih perlu diunggah dari paket lengkap repository. Jangan sertakan gambar rancangan hardware.
