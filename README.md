# Revisi IEEE — Diagnosis penyumbatan ganda dua tangki

## Naskah
- `main.tex`: IEEEtran, bahasa Indonesia. Kompilasi pdfLaTeX (dua kali) atau unggah ZIP ke Overleaf dan pilih `main.tex` sebagai main document.
- `figures/`: empat PDF GNUplot yang diberikan penulis, gambar rangkaian Wokwi, tiga cuplikan Serial Monitor, empat cuplikan Serial Plotter. Tidak ada grafik Matplotlib dalam naskah.
- `evidence/`: tangkapan layar Wokwi asli, terminal Python, dan terminal validasi. Panel plot pada paper dipotong dari tangkapan layar tersebut; tidak digambar ulang.

## Reproduksi
1. Jalankan `python -m pip install numpy scipy` lalu `python simulation.py` dari folder utama. Data sintetis menggunakan seed yang tetap. Script ini juga membuat ulang `arduino/replay.h`.
2. Jalankan `gnuplot plots.gp` dari folder utama. Empat PDF yang disertakan saat ini adalah file GNUplot aktual yang dikirim penulis.
3. Untuk Wokwi, gunakan pasangan file `arduino/monitor/sketch.ino` dan `arduino/monitor/diagram.json` untuk log serial; gunakan pasangan file di `arduino/plotter/` untuk grafik. Keduanya menggunakan dataset replay yang sama, bukan potensiometer sebagai sumber data saat replay. Folder `arduino/` juga berisi versi sumber multi-file untuk uji host/reproduksi.
4. Simpan log serial aktual sebagai `wokwi_log.txt` pada folder utama, kemudian jalankan `python validate_wokwi.py`. Hasil lengkap akan tersimpan di `data/wokwi_comparison.csv`.

## Status bukti
- Simulasi Python: data referensi CSV asli, tangkapan layar terminal penulis.
- GNUplot: empat PDF aktual kiriman penulis.
- Wokwi: tangkapan layar aktual dan hasil terminal validasi 361/361 sampel, 331 pasangan valid, 100% kesesuaian kelas termasuk inisialisasi.
- `Validasi_12_Sampel_Wokwi.csv` adalah perbandingan awal berdasarkan 12 sampel yang terlihat pada tangkapan layar, bukan log lengkap.
- Log mentah `wokwi_log.txt` serta `data/wokwi_comparison.csv` dari komputer penulis belum diterima. Metrik lengkap yang dilaporkan dalam paper berasal dari tangkapan layar terminal validasi, tidak dihitung ulang dari log mentah. Tidak ada data eksperimen fisik.
- Referensi dan struktur teori dipertahankan dari naskah awal. Naskah ini merupakan studi simulasi dalam format IEEE, bukan jaminan penerimaan publikasi.
