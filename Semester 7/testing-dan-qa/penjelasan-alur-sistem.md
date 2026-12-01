# Penjelasan Alur Sistem Informasi Minimarket (Sisi Admin)

Dokumen ini menjelaskan cara kerja sistem dengan bahasa sehari-hari. Pembacanya orang tua dan murid SMP, jadi tidak perlu paham pemrograman.

Isinya mengikuti 12 fitur yang ada di diagram. Setiap fitur dijelaskan dua kali:

- **Alur dari sisi Admin** (dari *activity diagram*): apa yang dilihat, ditekan, dan diisi oleh Admin.
- **Alur di balik layar** (dari *sequence diagram*): siapa meminta tolong kepada siapa sampai hasilnya muncul di layar.

Angka dalam kurung, misalnya *(urutan 1–7)*, adalah nomor pesan di sequence diagram. Pakai angka itu kalau ingin mencocokkan dengan gambarnya.

---

## 0. Mengenal Dulu Para Pemainnya

Bayangkan sebuah **kantor kecil milik minimarket**. Ada empat pihak yang bekerja sama:

| Pemain | Perumpamaan | Tugasnya | Nama di diagram |
|---|---|---|---|
| **Admin** | Pemilik atau petugas kantor | Orang yang memakai aplikasi. Dia menekan tombol dan mengisi data. | Admin |
| **Layar** | Meja depan atau loket | Bagian yang dilihat dan disentuh Admin: tampilan, tombol, formulir, kotak pesan. Layar tidak menyimpan data. | `UI...` dan `LoginPage` |
| **Pengatur** | Petugas administrasi | Menerima permintaan dari Layar, lalu mengurus semuanya. Dia yang menentukan data boleh disimpan atau tidak, dan apa yang harus ditampilkan. | `Control...` |
| **Penyimpanan** | Lemari arsip | Tempat semua data disimpan rapi, misalnya lemari karyawan, lemari absensi, lemari gaji. | `tbl_...` (tabel) |

Ada satu pemain pembantu, yaitu **Menu Utama**. Ini halaman induk berisi daftar menu. Admin memilih menu di sini, lalu Menu Utama membukakan layar yang sesuai.

### Aturan main yang selalu sama

1. Admin hanya berurusan dengan **Layar**.
2. Layar tidak boleh membuka lemari arsip sendiri. Layar harus minta tolong ke **Pengatur**.
3. Pengatur yang membuka **Penyimpanan**, mengambil atau mengubah data, lalu melapor hasilnya.
4. Setelah itu Pengatur menyuruh Layar menampilkan hasilnya (tabel, formulir, atau kotak pesan).
5. Setelah hasilnya tampil di Layar, tugas sistem selesai. Admin yang membaca dan memutuskan langkah berikutnya.

Alasannya sama seperti di kantor sungguhan. Kalau semua orang boleh mengacak-acak lemari arsip, data mudah hilang atau salah. Dengan satu petugas penjaga, aturannya jadi rapi dan aman.

### Istilah yang sering muncul

| Istilah | Artinya |
|---|---|
| **Kotak pesan (pop-up)** | Jendela kecil yang muncul di layar untuk memberi kabar, peringatan, atau bertanya "Yakin?" |
| **Konfirmasi** | Pertanyaan "Yakin mau lanjut?" sebelum data disimpan atau dihapus |
| **Formulir** | Halaman isian data, mirip formulir pendaftaran di atas kertas |
| **Kata kunci** | Kata yang diketik Admin di kolom pencarian |
| **Bekerja sendiri di dalam** | Di diagram digambar sebagai panah melingkar. Penyimpanan membaca, menyaring, atau mengubah barisnya sendiri tanpa bantuan pihak lain |
| **Termin** | Jangka waktu laporan yang dipilih Admin, misalnya per bulan |

### Peta besar perjalanan Admin

```
Login  ->  Menu Utama (tampil Dashboard)  ->  pilih salah satu menu:

   Dashboard              Data Karyawan              Data Absensi Karyawan
   Data Gaji Karyawan     Data Hak Akses             Data Kebijakan Perusahaan
   Data Toko Cabang       Data Cuti Karyawan         Laporan Data Absensi
   Laporan Data Gaji

                       ->  Logout  ->  kembali ke halaman Login
```

Daftar isi fitur: 1 Login, 2 Dashboard, 3 Logout, 4 Data Karyawan, 5 Data Absensi, 6 Laporan Absensi, 7 Data Gaji, 8 Laporan Gaji, 9 Data Hak Akses, 10 Data Kebijakan Perusahaan, 11 Data Toko Cabang, 12 Data Cuti Karyawan.

---

## 1. Login (Masuk ke Aplikasi)

**Untuk apa?** Memastikan hanya Admin yang punya nama pengguna dan kata sandi yang bisa masuk. Ini pintu depan aplikasi.

### Alur dari sisi Admin

1. Admin membuka aplikasi dan melihat **Formulir Login**.
2. Admin mengisi **username** dan **password**, lalu menekan tombol **Login**.
3. Sistem memeriksa isiannya.
   - **Cocok:** Admin masuk ke **Dashboard**. Selesai.
   - **Tidak cocok:** muncul pesan "Username atau Password salah", lalu Admin kembali ke Formulir Login untuk mencoba lagi.

### Alur di balik layar

**Menyiapkan formulir *(urutan 1–3)***
1. Admin membuka halaman login.
2. Layar Login meminta Pengatur Login menyiapkan formulir.
3. Pengatur Login menyuruh Layar menampilkan Formulir Login.

**Memeriksa data *(urutan 4–9)***
4. Admin mengetik username dan password, lalu menekan **Login**.
5. Layar Login menyerahkan username dan password ke Pengatur Login.
6. Pengatur Login meminta Penyimpanan Admin mencari data admin dengan username itu.
7. Penyimpanan Admin mencari di dalam lemarinya sendiri.
8. Penyimpanan Admin mengembalikan data admin tersebut (username, password, dan perannya).
9. Pengatur Login mencocokkan password yang diketik dengan password yang tersimpan.

**Hasilnya ada dua kemungkinan**
- **Cocok *(urutan 10–11)*:** Pengatur menyuruh Layar menampilkan kotak pesan "Login berhasil", lalu menampilkan Dashboard di Menu Utama.
- **Tidak cocok *(urutan 12–13)*:** Pengatur menyuruh Layar menampilkan peringatan "Username atau Password salah", lalu menampilkan Formulir Login lagi.

*Nama teknis di diagram: LoginPage, ControlLogin, tbl_admin.*

---

## 2. Dashboard (Ringkasan Minimarket)

**Untuk apa?** Memberi gambaran cepat keadaan minimarket tanpa harus membuka banyak menu. Ini halaman pertama yang dilihat setelah login.

### Alur dari sisi Admin

1. Admin membuka **Dashboard**.
2. Layar menampilkan **informasi tentang aktivitas minimarket**.
3. Selesai. Admin hanya membaca, tidak ada yang diisi.

### Alur di balik layar

**Membuka Dashboard *(urutan 1–3)***
1. Admin menekan menu **Dashboard** di Menu Utama.
2. Menu Utama membuka Layar Dashboard.
3. Layar Dashboard meminta Pengatur Dashboard mengumpulkan informasi.

**Mengumpulkan empat angka *(urutan 4–15)***

Pengatur Dashboard mendatangi empat lemari arsip satu per satu:

| Yang ditanyakan | Lemari yang didatangi | Cara Penyimpanan menjawab | Urutan |
|---|---|---|---|
| Berapa jumlah karyawan? | Penyimpanan Karyawan | Menghitung semua baris karyawan | 4–6 |
| Siapa yang absen hari ini? | Penyimpanan Absensi | Menyaring baris yang tanggalnya hari ini | 7–9 |
| Berapa total gaji? | Penyimpanan Gaji | Menjumlahkan semua gaji | 10–12 |
| Berapa jumlah toko? | Penyimpanan Toko | Menghitung semua baris toko | 13–15 |

**Menampilkan hasil *(urutan 16)***

Setelah keempat jawaban terkumpul, Pengatur Dashboard menyuruh Layar Dashboard menampilkan ringkasan itu.

*Nama teknis di diagram: UIDashboard, ControlDashboard, tbl_karyawan, tbl_absensi, tbl_gaji, tbl_toko.*

---

## 3. Logout (Keluar dari Aplikasi)

**Untuk apa?** Keluar dengan aman supaya orang lain tidak bisa memakai aplikasi lewat akun Admin yang masih terbuka.

### Alur dari sisi Admin

1. Admin menekan menu **Logout**.
2. Muncul pertanyaan konfirmasi. Admin punya dua pilihan:
   - **Cancel:** batal keluar, Admin kembali ke halaman utama.
   - **Logout:** sistem memproses keluarnya Admin.
3. Hasil proses:
   - **Berhasil:** muncul pesan "Logout berhasil" dan Admin diantar ke **Formulir Login**.
   - **Gagal:** muncul peringatan "Logout tidak berhasil" dan Admin tetap di halaman utama.

### Alur di balik layar

**Menanyakan konfirmasi *(urutan 1–4)***
1. Admin menekan menu **Logout** di Menu Utama.
2. Menu Utama membuka Layar Logout.
3. Layar Logout meminta Pengatur Logout menyiapkan pertanyaan konfirmasi.
4. Pengatur Logout menyuruh Layar menampilkan kotak pesan "Yakin ingin logout?".

**Kalau Admin memilih Logout *(urutan 5–11)***
5. Admin menekan tombol **Logout**.
6. Layar meminta Pengatur Logout memproses keluarnya Admin.
7. Pengatur Logout menghapus **sesi** milik Admin. Sesi itu semacam tanda pengenal yang menandakan Admin sedang masuk. Langkah ini dikerjakan Pengatur sendiri tanpa lemari arsip.
8. Kalau berhasil *(urutan 8–9)*: tampil pesan "Logout berhasil", lalu Layar menampilkan Formulir Login.
9. Kalau gagal *(urutan 10–11)*: tampil peringatan "Logout tidak berhasil", lalu Admin dikembalikan ke halaman utama.

**Kalau Admin memilih Cancel *(urutan 12–14)***
10. Admin menekan **Cancel**.
11. Layar memberi tahu Pengatur Logout bahwa Admin membatalkan.
12. Pengatur menyuruh Layar kembali ke halaman utama Admin.

*Nama teknis di diagram: UILogout, ControlLogout, LoginPage.*

---

## 4. Mengelola Data Karyawan

**Untuk apa?** Admin mencatat dan merawat data diri semua pegawai minimarket, mulai dari pegawai baru sampai yang sudah keluar.

**Data yang dikelola:** nama lengkap, NIK KTP, tempat dan tanggal lahir, jenis kelamin, agama, status pernikahan, alamat, nomor telepon, email, jabatan, tanggal masuk, status pegawai, toko tempat bekerja.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data karyawan**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Tambah Data**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Tambah Data.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Karyawan**, **Pengatur Data Karyawan**, dan **Penyimpanan Karyawan**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Data Karyawan.
3. Layar Data Karyawan meminta Pengatur Data Karyawan mengambilkan seluruh daftar.
4. Pengatur Data Karyawan meminta Penyimpanan Karyawan menyerahkan datanya.
5. Penyimpanan Karyawan membaca semua baris di lemarinya sendiri.
6. Penyimpanan Karyawan mengirim daftar itu kembali ke Pengatur Data Karyawan.
7. Pengatur Data Karyawan menyuruh Layar Data Karyawan menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Karyawan menyerahkan kata kunci ke Pengatur Data Karyawan *(11)*.
3. Pengatur Data Karyawan meminta Penyimpanan Karyawan mencarikan. Penyimpanan Karyawan menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Karyawan menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Karyawan menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Karyawan meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Karyawan meminta Pengatur Data Karyawan mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Karyawan meminta Penyimpanan Karyawan. Penyimpanan Karyawan menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Karyawan menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Karyawan meminta Pengatur Data Karyawan menyiapkan formulir; Pengatur Data Karyawan menyuruh layar menampilkan **Form Tambah Data** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Karyawan meminta konfirmasi, lalu Pengatur Data Karyawan menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Karyawan menyerahkan data ke Pengatur Data Karyawan *(38)*.
5. Pengatur Data Karyawan meminta Penyimpanan Karyawan menambahkan data. Penyimpanan Karyawan menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Karyawan menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Karyawan menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Karyawan meminta data baris itu ke Pengatur Data Karyawan; Pengatur Data Karyawan mengambilnya dari Penyimpanan Karyawan *(54–57)*.
3. Pengatur Data Karyawan menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Karyawan *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Karyawan menyerahkan nomor identitas dan data baru ke Pengatur Data Karyawan *(63)*.
6. Pengatur Data Karyawan meminta Penyimpanan Karyawan memperbarui. Penyimpanan Karyawan mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Karyawan meminta konfirmasi lewat Pengatur Data Karyawan, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Karyawan menyuruh Pengatur Data Karyawan menghapus data itu *(84)*.
4. Pengatur Data Karyawan meminta Penyimpanan Karyawan menghapus. Penyimpanan Karyawan membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

*Nama teknis di diagram: UIDataKaryawan, ControlKelolaDataKaryawan, tbl_karyawan.*

---

## 5. Mengelola Data Absensi Karyawan

**Untuk apa?** Admin mencatat kehadiran pegawai setiap hari: kapan masuk, kapan pulang, dan apakah hadir, izin, sakit, atau tidak masuk tanpa kabar.

**Data yang dikelola:** karyawan, tanggal, jam masuk, jam pulang, durasi kerja, durasi lembur, status kehadiran, keterangan.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data absensi karyawan**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Absensi Karyawan**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Absensi Karyawan.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Absensi Karyawan**, **Pengatur Data Absensi Karyawan**, dan **Penyimpanan Absensi Karyawan**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Absensi Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Data Absensi Karyawan.
3. Layar Data Absensi Karyawan meminta Pengatur Data Absensi Karyawan mengambilkan seluruh daftar.
4. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan menyerahkan datanya.
5. Penyimpanan Absensi Karyawan membaca semua baris di lemarinya sendiri.
6. Penyimpanan Absensi Karyawan mengirim daftar itu kembali ke Pengatur Data Absensi Karyawan.
7. Pengatur Data Absensi Karyawan menyuruh Layar Data Absensi Karyawan menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Absensi Karyawan menyerahkan kata kunci ke Pengatur Data Absensi Karyawan *(11)*.
3. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan mencarikan. Penyimpanan Absensi Karyawan menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Absensi Karyawan menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Absensi Karyawan menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Absensi Karyawan meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Absensi Karyawan meminta Pengatur Data Absensi Karyawan mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan. Penyimpanan Absensi Karyawan menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Absensi Karyawan menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Absensi Karyawan meminta Pengatur Data Absensi Karyawan menyiapkan formulir; Pengatur Data Absensi Karyawan menyuruh layar menampilkan **Form Absensi Karyawan** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Absensi Karyawan meminta konfirmasi, lalu Pengatur Data Absensi Karyawan menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Absensi Karyawan menyerahkan data ke Pengatur Data Absensi Karyawan *(38)*.
5. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan menambahkan data. Penyimpanan Absensi Karyawan menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Absensi Karyawan menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Absensi Karyawan menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Absensi Karyawan meminta data baris itu ke Pengatur Data Absensi Karyawan; Pengatur Data Absensi Karyawan mengambilnya dari Penyimpanan Absensi Karyawan *(54–57)*.
3. Pengatur Data Absensi Karyawan menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Absensi Karyawan *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Absensi Karyawan menyerahkan nomor identitas dan data baru ke Pengatur Data Absensi Karyawan *(63)*.
6. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan memperbarui. Penyimpanan Absensi Karyawan mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Absensi Karyawan meminta konfirmasi lewat Pengatur Data Absensi Karyawan, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Absensi Karyawan menyuruh Pengatur Data Absensi Karyawan menghapus data itu *(84)*.
4. Pengatur Data Absensi Karyawan meminta Penyimpanan Absensi Karyawan menghapus. Penyimpanan Absensi Karyawan membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

*Nama teknis di diagram: UIDataAbsensiKaryawan, ControlKelolaDataAbsensiKaryawan, tbl_absensi.*

---

## 6. Mengelola Laporan Data Absensi Karyawan

**Untuk apa?** Admin melihat rekap kehadiran pegawai dari data absensi, lalu mencetak, mengunduh, atau membagikannya kepada pihak yang membutuhkan.

**Isi laporan:** rekap kehadiran per termin: berapa kali hadir, izin, sakit, dan tidak masuk, serta total jam kerja dan lembur.

**Istilah penting:** *termin* adalah jangka waktu laporan yang dipilih Admin, misalnya satu bulan. Laporan yang dicetak, diunduh, atau dibagikan hanya berisi data pada termin itu.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel laporan data absensi karyawan**. Dari tabel itu Admin bisa mencari, melihat detail, atau mencetak laporan.

**Mencari dan melihat detail**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel menampilkan data yang cocok. Kalau tidak ada, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
3. Menekan **Cancel** saat mencari membuat tabel penuh tampil lagi.
4. Untuk melihat detail, Admin memilih satu baris lalu menekan **View**. Layar menampilkan detailnya, selesai.

**Mencetak laporan**

1. Admin menekan **Print**, lalu memilih **termin** dan menekan tombol termin.
2. Muncul **Form Termin**. Admin mengisi termin yang diinginkan.
3. Admin menekan **Print**. Sistem menanyakan konfirmasi.
4. Kalau laporan bisa dicetak: muncul pesan "Data berhasil dicetak" dan tampil **Hasil Akhir** laporan.
5. Kalau laporan tidak bisa dicetak: muncul peringatan "Data tidak bisa dicetak" dan Admin kembali memilih termin.
6. Menekan **Cancel** di formulir termin membatalkan pencetakan dan menampilkan tabel lagi.

**Setelah Hasil Akhir tampil, Admin punya tiga pilihan**

- **Download (unduh):** kalau berhasil muncul pesan "Berhasil terunduh" dan hasil unduhan. Kalau gagal muncul peringatan "Tidak dapat diunduh" dan Admin kembali ke Hasil Akhir.
- **Share (bagikan):** muncul **Form Share**. Admin mengisi tujuan pengiriman, lalu menekan **Share**. Kalau berhasil muncul pesan "Berhasil dibagikan" dan hasil pembagian. Kalau gagal muncul peringatan "Tidak dapat dibagikan". Menekan **Cancel** membatalkan dan kembali ke Hasil Akhir.
- **Cancel:** kembali ke tabel.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Laporan Data Absensi Karyawan**, **Pengatur Laporan Data Absensi Karyawan**, dan **Penyimpanan Absensi**.

**Membuka daftar laporan *(urutan 1–7)***

1. Admin menekan menu **Laporan Data Absensi Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Laporan Data Absensi Karyawan.
3. Layar Laporan Data Absensi Karyawan meminta Pengatur Laporan Data Absensi Karyawan mengambilkan seluruh daftar laporan.
4. Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi menyerahkan datanya.
5. Penyimpanan Absensi membaca semua barisnya sendiri, lalu mengirimkannya kembali ke Pengatur Laporan Data Absensi Karyawan.
6. Pengatur Laporan Data Absensi Karyawan menyuruh Layar Laporan Data Absensi Karyawan menampilkan tabel laporan.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Laporan Data Absensi Karyawan menyerahkan kata kunci ke Pengatur Laporan Data Absensi Karyawan, lalu Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi mencarikan. Penyimpanan Absensi menyaring barisnya dan melapor hasilnya *(11–14)*.
3. Kalau ada hasil, tabel tersaring ditampilkan *(15)*. Kalau tidak ada, tampil peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
4. Kalau Admin menekan **Cancel** *(18)*, daftar penuh diambil ulang dan ditampilkan *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Laporan Data Absensi Karyawan meminta Pengatur Laporan Data Absensi Karyawan mengambil detail baris itu. Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi, Penyimpanan Absensi menyaring baris yang nomornya sama, lalu mengirimnya kembali *(26–29)*.
3. Pengatur Laporan Data Absensi Karyawan menyuruh layar menampilkan detail laporan *(30)*.

**Mencetak *(urutan 31–53)***

1. Admin menekan **Print**, memilih termin, dan menekan tombol termin *(31–33)*.
2. Layar Laporan Data Absensi Karyawan meminta Pengatur Laporan Data Absensi Karyawan menyiapkan formulir, lalu **Form Termin** tampil *(34–35)*.
3. Admin mengisi termin *(36)*. Konfirmasi cetak ditanyakan lewat Pengatur, lalu kotak pesan konfirmasi tampil *(37–38)*.
4. Admin menekan **Print** *(39)*. Layar Laporan Data Absensi Karyawan menyerahkan termin ke Pengatur Laporan Data Absensi Karyawan *(40)*.
5. Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi mengambil data pada termin itu. Penyimpanan Absensi menyaring barisnya, lalu mengirimkannya *(41–43)*.
6. Kalau berhasil: tampil pesan "Data berhasil dicetak" dan **Hasil Akhir** laporan *(44–45)*.
7. Kalau gagal: tampil peringatan "Data tidak bisa dicetak" dan Admin kembali memilih termin *(46–47)*.
8. Kalau Admin menekan **Cancel** *(48)*, daftar penuh diambil ulang dan ditampilkan *(49–53)*.

**Mengunduh *(urutan 54–62)***

1. Admin menekan **Download** *(54)*. Layar Laporan Data Absensi Karyawan menyerahkan permintaan ke Pengatur Laporan Data Absensi Karyawan *(55)*.
2. Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi mengambil data pada termin itu, lalu Penyimpanan Absensi menyaring dan mengirimnya *(56–58)*.
3. Kalau berhasil: tampil pesan "Berhasil terunduh" dan hasil unduhan *(59–60)*.
4. Kalau gagal: tampil peringatan "Tidak dapat diunduh" dan Hasil Akhir *(61–62)*.

**Membagikan *(urutan 63–78)***

1. Admin menekan **Share** *(63)*. Layar Laporan Data Absensi Karyawan meminta Pengatur Laporan Data Absensi Karyawan menyiapkan formulir, lalu **Form Share** tampil *(64–65)*.
2. Admin mengisi tujuan lalu menekan **Share** *(66–67)*. Layar Laporan Data Absensi Karyawan menyerahkan termin dan tujuan ke Pengatur Laporan Data Absensi Karyawan *(68)*.
3. Pengatur Laporan Data Absensi Karyawan meminta Penyimpanan Absensi mengambil data pada termin itu, lalu Penyimpanan Absensi menyaring dan mengirimnya *(69–71)*.
4. Kalau berhasil: tampil pesan "Berhasil dibagikan" dan hasil pembagian *(72–73)*.
5. Kalau gagal: tampil peringatan "Tidak dapat dibagikan" dan Hasil Akhir *(74–75)*.
6. Kalau Admin menekan **Cancel** *(76)*, Layar Laporan Data Absensi Karyawan memberi tahu Pengatur Laporan Data Absensi Karyawan bahwa pembagian dibatalkan, lalu Hasil Akhir tampil lagi *(77–78)*.

*Nama teknis di diagram: UILaporanDataAbsensiKaryawan, ControlKelolaLaporanDataAbsensiKaryawan, tbl_absensi.*

---

## 7. Mengelola Data Gaji Karyawan

**Untuk apa?** Admin mencatat gaji setiap pegawai untuk tiap periode, lengkap dengan tunjangan dan potongannya.

**Data yang dikelola:** karyawan, periode, tanggal gaji, gaji pokok, tunjangan jabatan, tunjangan operasional, potongan, total gaji.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data gaji karyawan**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Tambah Data**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Tambah Data.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Gaji Karyawan**, **Pengatur Data Gaji Karyawan**, dan **Penyimpanan Gaji Karyawan**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Gaji Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Data Gaji Karyawan.
3. Layar Data Gaji Karyawan meminta Pengatur Data Gaji Karyawan mengambilkan seluruh daftar.
4. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan menyerahkan datanya.
5. Penyimpanan Gaji Karyawan membaca semua baris di lemarinya sendiri.
6. Penyimpanan Gaji Karyawan mengirim daftar itu kembali ke Pengatur Data Gaji Karyawan.
7. Pengatur Data Gaji Karyawan menyuruh Layar Data Gaji Karyawan menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Gaji Karyawan menyerahkan kata kunci ke Pengatur Data Gaji Karyawan *(11)*.
3. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan mencarikan. Penyimpanan Gaji Karyawan menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Gaji Karyawan menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Gaji Karyawan menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Gaji Karyawan meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Gaji Karyawan meminta Pengatur Data Gaji Karyawan mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan. Penyimpanan Gaji Karyawan menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Gaji Karyawan menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Gaji Karyawan meminta Pengatur Data Gaji Karyawan menyiapkan formulir; Pengatur Data Gaji Karyawan menyuruh layar menampilkan **Form Tambah Data** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Gaji Karyawan meminta konfirmasi, lalu Pengatur Data Gaji Karyawan menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Gaji Karyawan menyerahkan data ke Pengatur Data Gaji Karyawan *(38)*.
5. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan menambahkan data. Penyimpanan Gaji Karyawan menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Gaji Karyawan menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Gaji Karyawan menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Gaji Karyawan meminta data baris itu ke Pengatur Data Gaji Karyawan; Pengatur Data Gaji Karyawan mengambilnya dari Penyimpanan Gaji Karyawan *(54–57)*.
3. Pengatur Data Gaji Karyawan menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Gaji Karyawan *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Gaji Karyawan menyerahkan nomor identitas dan data baru ke Pengatur Data Gaji Karyawan *(63)*.
6. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan memperbarui. Penyimpanan Gaji Karyawan mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Gaji Karyawan meminta konfirmasi lewat Pengatur Data Gaji Karyawan, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Gaji Karyawan menyuruh Pengatur Data Gaji Karyawan menghapus data itu *(84)*.
4. Pengatur Data Gaji Karyawan meminta Penyimpanan Gaji Karyawan menghapus. Penyimpanan Gaji Karyawan membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

*Nama teknis di diagram: UIDataGajiKaryawan, ControlKelolaDataGajiKaryawan, tbl_gaji.*

---

## 8. Mengelola Laporan Data Gaji Karyawan

**Untuk apa?** Admin melihat rekap gaji pegawai dari data gaji, lalu mencetak, mengunduh, atau membagikannya kepada pihak yang membutuhkan.

**Isi laporan:** rekap gaji per termin: total gaji pokok, tunjangan, potongan, dan total gaji yang diterima.

**Istilah penting:** *termin* adalah jangka waktu laporan yang dipilih Admin, misalnya satu bulan. Laporan yang dicetak, diunduh, atau dibagikan hanya berisi data pada termin itu.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel laporan data gaji karyawan**. Dari tabel itu Admin bisa mencari, melihat detail, atau mencetak laporan.

**Mencari dan melihat detail**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel menampilkan data yang cocok. Kalau tidak ada, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
3. Menekan **Cancel** saat mencari membuat tabel penuh tampil lagi.
4. Untuk melihat detail, Admin memilih satu baris lalu menekan **View**. Layar menampilkan detailnya, selesai.

**Mencetak laporan**

1. Admin menekan **Print**, lalu memilih **termin** dan menekan tombol termin.
2. Muncul **Form Termin**. Admin mengisi termin yang diinginkan.
3. Admin menekan **Print**. Sistem menanyakan konfirmasi.
4. Kalau laporan bisa dicetak: muncul pesan "Data berhasil dicetak" dan tampil **Hasil Akhir** laporan.
5. Kalau laporan tidak bisa dicetak: muncul peringatan "Data tidak bisa dicetak" dan Admin kembali memilih termin.
6. Menekan **Cancel** di formulir termin membatalkan pencetakan dan menampilkan tabel lagi.

**Setelah Hasil Akhir tampil, Admin punya tiga pilihan**

- **Download (unduh):** kalau berhasil muncul pesan "Berhasil terunduh" dan hasil unduhan. Kalau gagal muncul peringatan "Tidak dapat diunduh" dan Admin kembali ke Hasil Akhir.
- **Share (bagikan):** muncul **Form Share**. Admin mengisi tujuan pengiriman, lalu menekan **Share**. Kalau berhasil muncul pesan "Berhasil dibagikan" dan hasil pembagian. Kalau gagal muncul peringatan "Tidak dapat dibagikan". Menekan **Cancel** membatalkan dan kembali ke Hasil Akhir.
- **Cancel:** kembali ke tabel.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Laporan Data Gaji Karyawan**, **Pengatur Laporan Data Gaji Karyawan**, dan **Penyimpanan Gaji**.

**Membuka daftar laporan *(urutan 1–7)***

1. Admin menekan menu **Laporan Data Gaji Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Laporan Data Gaji Karyawan.
3. Layar Laporan Data Gaji Karyawan meminta Pengatur Laporan Data Gaji Karyawan mengambilkan seluruh daftar laporan.
4. Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji menyerahkan datanya.
5. Penyimpanan Gaji membaca semua barisnya sendiri, lalu mengirimkannya kembali ke Pengatur Laporan Data Gaji Karyawan.
6. Pengatur Laporan Data Gaji Karyawan menyuruh Layar Laporan Data Gaji Karyawan menampilkan tabel laporan.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Laporan Data Gaji Karyawan menyerahkan kata kunci ke Pengatur Laporan Data Gaji Karyawan, lalu Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji mencarikan. Penyimpanan Gaji menyaring barisnya dan melapor hasilnya *(11–14)*.
3. Kalau ada hasil, tabel tersaring ditampilkan *(15)*. Kalau tidak ada, tampil peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
4. Kalau Admin menekan **Cancel** *(18)*, daftar penuh diambil ulang dan ditampilkan *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Laporan Data Gaji Karyawan meminta Pengatur Laporan Data Gaji Karyawan mengambil detail baris itu. Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji, Penyimpanan Gaji menyaring baris yang nomornya sama, lalu mengirimnya kembali *(26–29)*.
3. Pengatur Laporan Data Gaji Karyawan menyuruh layar menampilkan detail laporan *(30)*.

**Mencetak *(urutan 31–53)***

1. Admin menekan **Print**, memilih termin, dan menekan tombol termin *(31–33)*.
2. Layar Laporan Data Gaji Karyawan meminta Pengatur Laporan Data Gaji Karyawan menyiapkan formulir, lalu **Form Termin** tampil *(34–35)*.
3. Admin mengisi termin *(36)*. Konfirmasi cetak ditanyakan lewat Pengatur, lalu kotak pesan konfirmasi tampil *(37–38)*.
4. Admin menekan **Print** *(39)*. Layar Laporan Data Gaji Karyawan menyerahkan termin ke Pengatur Laporan Data Gaji Karyawan *(40)*.
5. Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji mengambil data pada termin itu. Penyimpanan Gaji menyaring barisnya, lalu mengirimkannya *(41–43)*.
6. Kalau berhasil: tampil pesan "Data berhasil dicetak" dan **Hasil Akhir** laporan *(44–45)*.
7. Kalau gagal: tampil peringatan "Data tidak bisa dicetak" dan Admin kembali memilih termin *(46–47)*.
8. Kalau Admin menekan **Cancel** *(48)*, daftar penuh diambil ulang dan ditampilkan *(49–53)*.

**Mengunduh *(urutan 54–62)***

1. Admin menekan **Download** *(54)*. Layar Laporan Data Gaji Karyawan menyerahkan permintaan ke Pengatur Laporan Data Gaji Karyawan *(55)*.
2. Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji mengambil data pada termin itu, lalu Penyimpanan Gaji menyaring dan mengirimnya *(56–58)*.
3. Kalau berhasil: tampil pesan "Berhasil terunduh" dan hasil unduhan *(59–60)*.
4. Kalau gagal: tampil peringatan "Tidak dapat diunduh" dan Hasil Akhir *(61–62)*.

**Membagikan *(urutan 63–78)***

1. Admin menekan **Share** *(63)*. Layar Laporan Data Gaji Karyawan meminta Pengatur Laporan Data Gaji Karyawan menyiapkan formulir, lalu **Form Share** tampil *(64–65)*.
2. Admin mengisi tujuan lalu menekan **Share** *(66–67)*. Layar Laporan Data Gaji Karyawan menyerahkan termin dan tujuan ke Pengatur Laporan Data Gaji Karyawan *(68)*.
3. Pengatur Laporan Data Gaji Karyawan meminta Penyimpanan Gaji mengambil data pada termin itu, lalu Penyimpanan Gaji menyaring dan mengirimnya *(69–71)*.
4. Kalau berhasil: tampil pesan "Berhasil dibagikan" dan hasil pembagian *(72–73)*.
5. Kalau gagal: tampil peringatan "Tidak dapat dibagikan" dan Hasil Akhir *(74–75)*.
6. Kalau Admin menekan **Cancel** *(76)*, Layar Laporan Data Gaji Karyawan memberi tahu Pengatur Laporan Data Gaji Karyawan bahwa pembagian dibatalkan, lalu Hasil Akhir tampil lagi *(77–78)*.

*Nama teknis di diagram: UILaporanDataGajiKaryawan, ControlKelolaLaporanDataGajiKaryawan, tbl_gaji.*

---

## 9. Mengelola Data Hak Akses

**Untuk apa?** Admin mengatur menu apa saja yang boleh dipakai seorang pegawai, dan sejauh mana: hanya melihat, boleh menambah, boleh mengubah, atau boleh menghapus.

**Data yang dikelola:** karyawan yang diberi akses, nama menu, boleh lihat, boleh tambah, boleh ubah, boleh hapus.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data hak akses**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Pilih Data Karyawan**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Pilih Data Karyawan.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

**Catatan khusus fitur ini:** pada langkah tambah, formulirnya bernama *Form Pilih Data Karyawan*. Admin lebih dulu memilih pegawai mana yang akan diberi hak akses, lalu mengisi menu apa saja yang boleh ia pakai.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Hak Akses**, **Pengatur Data Hak Akses**, dan **Penyimpanan Hak Akses**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Hak Akses** di Menu Utama.
2. Menu Utama membuka Layar Data Hak Akses.
3. Layar Data Hak Akses meminta Pengatur Data Hak Akses mengambilkan seluruh daftar.
4. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses menyerahkan datanya.
5. Penyimpanan Hak Akses membaca semua baris di lemarinya sendiri.
6. Penyimpanan Hak Akses mengirim daftar itu kembali ke Pengatur Data Hak Akses.
7. Pengatur Data Hak Akses menyuruh Layar Data Hak Akses menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Hak Akses menyerahkan kata kunci ke Pengatur Data Hak Akses *(11)*.
3. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses mencarikan. Penyimpanan Hak Akses menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Hak Akses menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Hak Akses menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Hak Akses meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Hak Akses meminta Pengatur Data Hak Akses mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses. Penyimpanan Hak Akses menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Hak Akses menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Hak Akses meminta Pengatur Data Hak Akses menyiapkan formulir; Pengatur Data Hak Akses menyuruh layar menampilkan **Form Pilih Data Karyawan** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Hak Akses meminta konfirmasi, lalu Pengatur Data Hak Akses menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Hak Akses menyerahkan data ke Pengatur Data Hak Akses *(38)*.
5. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses menambahkan data. Penyimpanan Hak Akses menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Hak Akses menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Hak Akses menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Hak Akses meminta data baris itu ke Pengatur Data Hak Akses; Pengatur Data Hak Akses mengambilnya dari Penyimpanan Hak Akses *(54–57)*.
3. Pengatur Data Hak Akses menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Hak Akses *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Hak Akses menyerahkan nomor identitas dan data baru ke Pengatur Data Hak Akses *(63)*.
6. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses memperbarui. Penyimpanan Hak Akses mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Hak Akses meminta konfirmasi lewat Pengatur Data Hak Akses, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Hak Akses menyuruh Pengatur Data Hak Akses menghapus data itu *(84)*.
4. Pengatur Data Hak Akses meminta Penyimpanan Hak Akses menghapus. Penyimpanan Hak Akses membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

**Catatan khusus fitur ini:** pada urutan 32–33 dan 45, Pengatur menyuruh Layar menampilkan *Form Pilih Data Karyawan*, bukan formulir tambah biasa.

*Nama teknis di diagram: UIDataHakAkses, ControlKelolaDataHakAkses, tbl_hak_akses.*

---

## 10. Mengelola Data Kebijakan Perusahaan

**Untuk apa?** Admin menyimpan aturan dan kebijakan perusahaan supaya mudah dicari dan dibaca kembali, misalnya aturan jam kerja atau aturan cuti.

**Data yang dikelola:** judul kebijakan, isi kebijakan, tanggal mulai berlaku, status.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data kebijakan perusahaan**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Tambah Data**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Tambah Data.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Kebijakan Perusahaan**, **Pengatur Data Kebijakan Perusahaan**, dan **Penyimpanan Kebijakan Perusahaan**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Kebijakan Perusahaan** di Menu Utama.
2. Menu Utama membuka Layar Data Kebijakan Perusahaan.
3. Layar Data Kebijakan Perusahaan meminta Pengatur Data Kebijakan Perusahaan mengambilkan seluruh daftar.
4. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan menyerahkan datanya.
5. Penyimpanan Kebijakan Perusahaan membaca semua baris di lemarinya sendiri.
6. Penyimpanan Kebijakan Perusahaan mengirim daftar itu kembali ke Pengatur Data Kebijakan Perusahaan.
7. Pengatur Data Kebijakan Perusahaan menyuruh Layar Data Kebijakan Perusahaan menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Kebijakan Perusahaan menyerahkan kata kunci ke Pengatur Data Kebijakan Perusahaan *(11)*.
3. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan mencarikan. Penyimpanan Kebijakan Perusahaan menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Kebijakan Perusahaan meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Kebijakan Perusahaan meminta Pengatur Data Kebijakan Perusahaan mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan. Penyimpanan Kebijakan Perusahaan menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Kebijakan Perusahaan meminta Pengatur Data Kebijakan Perusahaan menyiapkan formulir; Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan **Form Tambah Data** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Kebijakan Perusahaan meminta konfirmasi, lalu Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Kebijakan Perusahaan menyerahkan data ke Pengatur Data Kebijakan Perusahaan *(38)*.
5. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan menambahkan data. Penyimpanan Kebijakan Perusahaan menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Kebijakan Perusahaan meminta data baris itu ke Pengatur Data Kebijakan Perusahaan; Pengatur Data Kebijakan Perusahaan mengambilnya dari Penyimpanan Kebijakan Perusahaan *(54–57)*.
3. Pengatur Data Kebijakan Perusahaan menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Kebijakan Perusahaan *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Kebijakan Perusahaan menyerahkan nomor identitas dan data baru ke Pengatur Data Kebijakan Perusahaan *(63)*.
6. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan memperbarui. Penyimpanan Kebijakan Perusahaan mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Kebijakan Perusahaan meminta konfirmasi lewat Pengatur Data Kebijakan Perusahaan, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Kebijakan Perusahaan menyuruh Pengatur Data Kebijakan Perusahaan menghapus data itu *(84)*.
4. Pengatur Data Kebijakan Perusahaan meminta Penyimpanan Kebijakan Perusahaan menghapus. Penyimpanan Kebijakan Perusahaan membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

*Nama teknis di diagram: UIDataKebijakanPerusahaan, ControlKelolaDataKebijakanPerusahaan, tbl_kebijakan.*

---

## 11. Mengelola Data Toko Cabang

**Untuk apa?** Admin mencatat daftar cabang minimarket beserta alamat dan kepala tokonya.

**Data yang dikelola:** nama toko, alamat, kota, kepala toko, nomor telepon.

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data toko cabang**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Tambah Data**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Tambah Data.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Toko Cabang**, **Pengatur Data Toko Cabang**, dan **Penyimpanan Toko Cabang**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Toko Cabang** di Menu Utama.
2. Menu Utama membuka Layar Data Toko Cabang.
3. Layar Data Toko Cabang meminta Pengatur Data Toko Cabang mengambilkan seluruh daftar.
4. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang menyerahkan datanya.
5. Penyimpanan Toko Cabang membaca semua baris di lemarinya sendiri.
6. Penyimpanan Toko Cabang mengirim daftar itu kembali ke Pengatur Data Toko Cabang.
7. Pengatur Data Toko Cabang menyuruh Layar Data Toko Cabang menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Toko Cabang menyerahkan kata kunci ke Pengatur Data Toko Cabang *(11)*.
3. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang mencarikan. Penyimpanan Toko Cabang menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Toko Cabang menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Toko Cabang menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Toko Cabang meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Toko Cabang meminta Pengatur Data Toko Cabang mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang. Penyimpanan Toko Cabang menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Toko Cabang menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Toko Cabang meminta Pengatur Data Toko Cabang menyiapkan formulir; Pengatur Data Toko Cabang menyuruh layar menampilkan **Form Tambah Data** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Toko Cabang meminta konfirmasi, lalu Pengatur Data Toko Cabang menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Toko Cabang menyerahkan data ke Pengatur Data Toko Cabang *(38)*.
5. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang menambahkan data. Penyimpanan Toko Cabang menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Toko Cabang menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Toko Cabang menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Toko Cabang meminta data baris itu ke Pengatur Data Toko Cabang; Pengatur Data Toko Cabang mengambilnya dari Penyimpanan Toko Cabang *(54–57)*.
3. Pengatur Data Toko Cabang menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Toko Cabang *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Toko Cabang menyerahkan nomor identitas dan data baru ke Pengatur Data Toko Cabang *(63)*.
6. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang memperbarui. Penyimpanan Toko Cabang mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Toko Cabang meminta konfirmasi lewat Pengatur Data Toko Cabang, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Toko Cabang menyuruh Pengatur Data Toko Cabang menghapus data itu *(84)*.
4. Pengatur Data Toko Cabang meminta Penyimpanan Toko Cabang menghapus. Penyimpanan Toko Cabang membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

*Nama teknis di diagram: UIDataTokoCabang, ControlKelolaDataTokoCabang, tbl_toko.*

---

## 12. Mengelola Data Cuti Karyawan

**Untuk apa?** Admin mencatat pengajuan cuti pegawai, lalu memutuskan apakah cuti itu disetujui atau ditolak.

**Data yang dikelola:** karyawan, jenis cuti, tanggal mulai, tanggal selesai, lama cuti, alasan, status (menunggu, disetujui, atau ditolak).

### Alur dari sisi Admin

Awalnya Admin melihat **tabel data cuti karyawan**. Dari tabel itu ada lima hal yang bisa dilakukan: cari, lihat detail, tambah, ubah, dan hapus.

**Mencari data**

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search**.
2. Kalau ada yang cocok, tabel hanya menampilkan data yang cocok.
3. Kalau tidak ada yang cocok, muncul peringatan "Data yang dicari tidak ada" dan tabel tampil kosong.
4. Kalau Admin menekan **Cancel**, pencarian dibatalkan dan tabel penuh tampil lagi.

**Melihat detail**

1. Admin memilih satu baris, lalu menekan **View**.
2. Layar menampilkan data lengkap baris itu. Selesai.

**Menambah data**

1. Admin menekan **Add**. Muncul **Form Tambah Data**.
2. Admin mengisi data, lalu menekan **Save**. Sebelum disimpan, sistem menanyakan konfirmasi.
3. Kalau isian lengkap: data tersimpan, muncul pesan "Data berhasil ditambahkan", dan tabel diperbarui.
4. Kalau ada isian yang kurang: muncul peringatan "Data tidak lengkap" dan Admin dikembalikan ke Form Tambah Data.
5. Kalau Admin menekan **Cancel**, penambahan dibatalkan dan tabel tampil lagi.

**Mengubah data**

1. Admin memilih satu baris, lalu menekan **Edit**. Muncul **Form Edit Data** berisi data lama.
2. Admin mengubah isiannya, lalu menekan **Save**. Sistem menanyakan konfirmasi.
3. Kalau lengkap: muncul pesan "Data berhasil diedit" dan tabel diperbarui.
4. Kalau ada yang kurang: muncul peringatan "Data tidak lengkap" dan Admin kembali ke Form Edit Data.
5. Kalau Admin menekan **Cancel**, perubahan dibatalkan.

**Menghapus data**

1. Admin memilih satu baris, lalu menekan **Delete**. Muncul pertanyaan konfirmasi.
2. Kalau Admin menjawab **No**, tidak ada yang dihapus dan tabel tampil lagi.
3. Kalau Admin menjawab **Yes** dan datanya masih ada: data dihapus, muncul pesan "Data berhasil dihapus", dan tabel diperbarui.
4. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

**Menyetujui atau menolak cuti (khusus fitur ini)**

Selain lima hal di atas, tabel cuti punya satu kegiatan lagi, yaitu **Approval** (persetujuan).

1. Admin memilih satu baris pengajuan cuti, lalu menekan **Approve** (setuju) atau **Reject** (tolak).
2. Sistem menanyakan konfirmasi.
3. Kalau Admin menjawab **No**, tidak ada yang berubah dan tabel tampil lagi.
4. Kalau Admin menjawab **Yes** dan datanya masih ada: status cuti berubah menjadi *disetujui* atau *ditolak*, lalu tabel diperbarui.
5. Kalau datanya ternyata sudah tidak ada: muncul peringatan "Data terpilih tidak tersedia" dan Admin diminta memilih data lagi.

### Alur di balik layar

Pelaku yang terlibat: Admin, Menu Utama, **Layar Data Cuti Karyawan**, **Pengatur Data Cuti Karyawan**, dan **Penyimpanan Cuti Karyawan**.

**Membuka daftar *(urutan 1–7)***

1. Admin menekan menu **Data Cuti Karyawan** di Menu Utama.
2. Menu Utama membuka Layar Data Cuti Karyawan.
3. Layar Data Cuti Karyawan meminta Pengatur Data Cuti Karyawan mengambilkan seluruh daftar.
4. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan menyerahkan datanya.
5. Penyimpanan Cuti Karyawan membaca semua baris di lemarinya sendiri.
6. Penyimpanan Cuti Karyawan mengirim daftar itu kembali ke Pengatur Data Cuti Karyawan.
7. Pengatur Data Cuti Karyawan menyuruh Layar Data Cuti Karyawan menampilkan tabelnya.

**Mencari *(urutan 8–23)***

1. Admin menekan kolom pencarian, mengetik kata kunci, lalu menekan **Search** *(8–10)*.
2. Layar Data Cuti Karyawan menyerahkan kata kunci ke Pengatur Data Cuti Karyawan *(11)*.
3. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan mencarikan. Penyimpanan Cuti Karyawan menyaring barisnya, lalu melapor hasilnya *(12–14)*.
4. Kalau ada hasil, Pengatur Data Cuti Karyawan menyuruh layar menampilkan tabel yang sudah tersaring *(15)*.
5. Kalau tidak ada hasil, Pengatur Data Cuti Karyawan menyuruh layar menampilkan peringatan "Data yang dicari tidak ada" dan tabel kosong *(16–17)*.
6. Kalau Admin menekan **Cancel** *(18)*, Layar Data Cuti Karyawan meminta daftar penuh lagi dengan jalan yang sama seperti membuka daftar *(19–23)*.

**Melihat detail *(urutan 24–30)***

1. Admin memilih satu baris dan menekan **View** *(24–25)*.
2. Layar Data Cuti Karyawan meminta Pengatur Data Cuti Karyawan mengambil data lengkap baris itu, berdasarkan nomor identitasnya *(26)*.
3. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan. Penyimpanan Cuti Karyawan menyaring baris yang nomornya sama, lalu mengirimnya kembali *(27–29)*.
4. Pengatur Data Cuti Karyawan menyuruh layar menampilkan detailnya *(30)*.

**Menambah *(urutan 31–51)***

1. Admin menekan **Add** *(31)*.
2. Layar Data Cuti Karyawan meminta Pengatur Data Cuti Karyawan menyiapkan formulir; Pengatur Data Cuti Karyawan menyuruh layar menampilkan **Form Tambah Data** *(32–33)*.
3. Admin mengisi data *(34)*. Layar Data Cuti Karyawan meminta konfirmasi, lalu Pengatur Data Cuti Karyawan menyuruh layar menampilkan kotak pesan konfirmasi *(35–36)*.
4. Admin menekan **Save** *(37)*. Layar Data Cuti Karyawan menyerahkan data ke Pengatur Data Cuti Karyawan *(38)*.
5. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan menambahkan data. Penyimpanan Cuti Karyawan menambah satu baris baru, lalu melapor bahwa data tersimpan *(39–41)*.
6. Kalau berhasil, Pengatur Data Cuti Karyawan menyuruh layar menampilkan pesan "Data berhasil ditambahkan" dan tabel terbaru *(42–43)*.
7. Kalau isian tidak lengkap, Pengatur Data Cuti Karyawan menyuruh layar menampilkan peringatan "Data tidak lengkap" dan formulir lagi *(44–45)*.
8. Kalau Admin menekan **Cancel** *(46)*, daftar penuh diambil ulang dan ditampilkan *(47–51)*.

**Mengubah *(urutan 52–78)***

1. Admin memilih satu baris dan menekan **Edit** *(52–53)*.
2. Layar Data Cuti Karyawan meminta data baris itu ke Pengatur Data Cuti Karyawan; Pengatur Data Cuti Karyawan mengambilnya dari Penyimpanan Cuti Karyawan *(54–57)*.
3. Pengatur Data Cuti Karyawan menyuruh layar menampilkan **Form Edit Data** berisi data lama *(58)*.
4. Admin mengubah isian *(59)*. Konfirmasi ditanyakan lewat Pengatur Data Cuti Karyawan *(60–61)*.
5. Admin menekan **Save** *(62)*. Layar Data Cuti Karyawan menyerahkan nomor identitas dan data baru ke Pengatur Data Cuti Karyawan *(63)*.
6. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan memperbarui. Penyimpanan Cuti Karyawan mengganti isi barisnya, lalu melapor bahwa data terupdate *(64–66)*.
7. Ada tiga kemungkinan akhir:
   - Berhasil: pesan "Data berhasil diedit" dan tabel terbaru *(67–68)*.
   - Isian tidak lengkap: peringatan "Data tidak lengkap" dan Form Edit Data lagi *(69–70)*.
   - Data yang dipilih ternyata sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(71–72)*.
8. Kalau Admin menekan **Cancel** *(73)*, daftar penuh ditampilkan lagi *(74–78)*.

**Menghapus *(urutan 79–97)***

1. Admin memilih satu baris dan menekan **Delete** *(79–80)*.
2. Layar Data Cuti Karyawan meminta konfirmasi lewat Pengatur Data Cuti Karyawan, lalu kotak pesan "Yakin hapus?" tampil *(81–82)*.
3. Kalau Admin menekan **Yes** *(83)*, Layar Data Cuti Karyawan menyuruh Pengatur Data Cuti Karyawan menghapus data itu *(84)*.
4. Pengatur Data Cuti Karyawan meminta Penyimpanan Cuti Karyawan menghapus. Penyimpanan Cuti Karyawan membuang barisnya, lalu melapor bahwa data terhapus *(85–87)*.
5. Hasil akhirnya:
   - Berhasil: pesan "Data berhasil dihapus" dan tabel terbaru *(88–89)*.
   - Data sudah tidak ada: peringatan "Data terpilih tidak tersedia" dan tabel *(90–91)*.
6. Kalau Admin menekan **No** *(92)*, tidak ada yang dihapus dan daftar penuh ditampilkan lagi *(93–97)*.

**Menyetujui cuti *(urutan 98–115)***

1. Admin memilih satu baris dan menekan **Approve** *(98–99)*.
2. Layar Data Cuti Karyawan meminta konfirmasi lewat Pengatur Data Cuti Karyawan, lalu kotak pesan "Yakin menyetujui?" tampil *(100–101)*.
3. Kalau Admin menekan **Yes** *(102)*, Layar menyuruh Pengatur menyetujui cuti itu *(103)*.
4. Pengatur meminta Penyimpanan Cuti Karyawan mengubah status cuti menjadi *disetujui*. Penyimpanan mengganti status di barisnya, lalu melapor bahwa status terupdate *(104–106)*.
5. Hasil akhirnya: tabel terbaru tampil *(107)*. Kalau data sudah tidak ada, tampil peringatan "Data terpilih tidak tersedia" lalu tabel *(108–109)*.
6. Kalau Admin menekan **No** *(110)*, tidak ada yang berubah dan daftar penuh ditampilkan lagi *(111–115)*.

**Menolak cuti *(urutan 116–133)***

Langkahnya sama dengan menyetujui, hanya statusnya menjadi *ditolak*.

1. Admin memilih satu baris dan menekan **Reject** *(116–117)*.
2. Kotak pesan "Yakin menolak?" tampil lewat Pengatur *(118–119)*.
3. Kalau Admin menekan **Yes** *(120)*, Layar menyuruh Pengatur menolak cuti itu *(121)*.
4. Pengatur meminta Penyimpanan Cuti Karyawan mengubah status menjadi *ditolak*, lalu Penyimpanan melapor bahwa status terupdate *(122–124)*.
5. Hasil akhirnya: tabel terbaru *(125)*, atau peringatan "Data terpilih tidak tersedia" lalu tabel *(126–127)*.
6. Kalau Admin menekan **No** *(128)*, daftar penuh ditampilkan lagi *(129–133)*.

*Nama teknis di diagram: UIDataCutiKaryawan, ControlKelolaDataCutiKaryawan, tbl_cuti.*
