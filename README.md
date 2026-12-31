# Kalkulator

Proyek Python untuk kalkulator ekspresi, konversi suhu, dan perhitungan bangun datar serta bangun ruang.

## Menjalankan

```powershell
python utama.py
```

## Push otomatis

Di komputer Windows ini, tugas `Kalkulator Auto Push` memantau perubahan file, menunggu penyimpanan selesai, lalu membuat commit dan mengirimkannya ke GitHub. Repository ini bersifat publik; perubahan yang berhasil dipush dapat dilihat siapa saja. Push memerlukan koneksi internet dan autentikasi GitHub yang aktif.

Log watcher: `.auto-push.log` (tidak ikut diunggah). Untuk menghentikan otomatisasi:

```powershell
Unregister-ScheduledTask -TaskName "Kalkulator Auto Push" -Confirm:$false
```
Watcher memeriksa file setiap 2 detik dan mengirim perubahan setelah isi file stabil sekitar 4 detik.
Jika push gagal, jalankan `git push origin main` setelah koneksi pulih.
Watcher berhenti saat sesi Windows berakhir dan mulai lagi setelah Anda masuk kembali.
