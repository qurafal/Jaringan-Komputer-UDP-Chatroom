# UDP Chatroom Sederhana (Lokal)

Chatroom CLI sederhana yang dibuat menggunakan Python dan protokol UDP. Projek ini menggunakan multithreading agar Anda bisa mengirim dan menerima pesan di waktu yang bersamaan pada satu komputer yang sama.

---

## Fitur

* Pesan Real-Time: Menggunakan thread terpisah untuk mengirim dan menerima pesan secara bersamaan.
* Identitas Otomatis: Setiap pengguna diidentifikasi dengan format IP#Port (Port diacak otomatis oleh sistem).
* Broadcast: Server akan meneruskan pesan dari satu pengguna ke semua orang yang sedang terhubung.
* Teks Terminal Rapi: Menggunakan kode ANSI untuk menimpa input mentah, sehingga riwayat obrolan tidak berantakan saat sedang mengetik.

---

## Struktur File

* Server.py — Menangani lalu lintas pesan dan meneruskannya ke semua klien.
* Client1.py — Aplikasi klien untuk masuk ke ruang obrolan dan mengirim pesan.

---

## Cara Menjalankan secara Lokal

### 1. Jalankan Server
Buka terminal/command prompt pertama, lalu jalankan file server:
python Server.py

### 2. Jalankan Klien (Buka Beberapa Terminal)
Untuk mensimulasikan chatroom, buka beberapa terminal baru secara terpisah. Pada setiap terminal baru tersebut, jalankan file klien:
python Client1.py

### 3. Langkah Pengisian di Terminal Klien
* Saat program klien berjalan, Anda akan diminta memasukkan IP. Ketik IP lokal: 127.0.0.1 dan seterusnya
* Setelah berhasil terhubung, Anda bisa langsung mengetik pesan di masing-masing terminal klien dan tekan Enter untuk mengirim.
* Pesan yang dikirim dari satu terminal klien akan otomatis muncul di terminal klien lainnya.
* Untuk keluar dari aplikasi klien, ketik EXIT (huruf besar) atau tekan Ctrl + C.