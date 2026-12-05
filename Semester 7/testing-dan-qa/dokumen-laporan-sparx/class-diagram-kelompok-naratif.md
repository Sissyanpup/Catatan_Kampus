# Penjelasan class diagram sistem informasi minimarket (Kelompok 4)

## Cara membaca class diagram

Dokumen ini menceritakan class diagram sistem informasi minimarket milik Kelompok 4 dalam bentuk paragraf, dengan bahasa sehari-hari yang bisa dipahami orang tua maupun murid SMP. Hanya ada satu diagram, tetapi isinya mencakup keenam pengguna: Admin, Kepala Gudang, Kurir, Kasir, Kepala Toko, dan Pembeli.

Bila use case diagram menunjukkan siapa mengerjakan apa, class diagram menunjukkan bahan bangunan aplikasinya: halaman apa saja yang ada, data apa saja yang disimpan, dan bagaimana semuanya saling terhubung. Gambarnya mirip denah kantor. Ada 45 kotak, dan setiap kotak dibagi menjadi tiga lapis. Lapis atas berisi nama kotak. Lapis tengah berisi atribut, yaitu isian yang disimpan kotak itu, seperti nama, tanggal, atau jumlah. Lapis bawah berisi operasi, yaitu pekerjaan yang bisa dilakukan kotak itu, seperti add (menambah), edit (mengubah), delete (menghapus), search (mencari), view (melihat rincian), dan print (mencetak).

Tanda di depan atribut dan operasi menunjukkan siapa yang boleh memakainya. Tanda minus (-) berarti tertutup: isian itu hanya boleh diubah lewat pekerjaan kotak itu sendiri, seperti lemari yang kuncinya dipegang satu petugas. Tanda plus (+) berarti terbuka: kotak lain boleh memanggilnya.

Kotak-kotak itu terbagi menjadi empat jenis.

1. **Halaman utama**, ditandai tulisan interface. Ada tujuh: Login dan enam menu utama, satu untuk tiap pengguna (Main_Admin, Main_Gudang, Main_Kurir, Main_Kasir, Main_KepalaToko, dan Main_Pembeli). Isi menu utama berupa daftar tombol, misalnya ui_menu_dashboard untuk tombol Dashboard dan ui_menu_logout untuk tombol Logout.
2. **Halaman pendukung**, yaitu Dashboard dan Logout.
3. **Pengatur**, yaitu empat kotak berawalan Controller milik Kasir. Pengatur menerima perintah dari menu lalu mengurus datanya, seperti petugas administrasi di loket.
4. **Tabel data**, yaitu 32 kotak berawalan tbl, Table, atau Rep. Tabel adalah lemari arsip tempat data disimpan.

Kotak-kotak dihubungkan oleh 63 garis lurus yang disebut asosiasi. Di kedua ujung garis tertulis angka: 1 berarti tepat satu, dan * berarti banyak. Cara membacanya, angka yang menempel di dekat sebuah kotak menunjukkan berapa banyak isi kotak itu untuk satu isi kotak di seberangnya. Contohnya garis tbl_karyawan dan tbl_absensi: angka 1 ada di dekat tbl_karyawan dan * di dekat tbl_absensi. Artinya satu karyawan punya banyak catatan absensi, sedangkan satu catatan absensi hanya milik satu karyawan. Hubungan semacam ini disebut satu ke banyak. Bila kedua ujungnya 1, hubungannya satu ke satu.

## 1. Pintu masuk: Login, Dashboard, Logout, dan akun pengguna

Kotak Login berisi dua isian, yaitu username dan password. Login bergaris ke keenam menu utama dengan angka 1 di kedua ujung. Artinya satu kali login yang berhasil membuka tepat satu menu utama, sesuai peran orang yang masuk. Kasir yang login dibawa ke Main_Kasir, Pembeli yang login dibawa ke Main_Pembeli, dan begitu seterusnya.

Kotak Dashboard juga bergaris ke keenam menu utama dengan angka 1 di kedua ujung. Setiap menu utama punya tepat satu Dashboard, yaitu halaman ringkasan yang tampil pertama kali setelah masuk.

Kotak Logout menyimpan dua pekerjaan: konfirmasi_logout untuk menanyakan "Yakin ingin keluar?", dan hapus_sesi untuk menghapus tanda bahwa pengguna sedang masuk. Setiap menu utama punya tombol ui_menu_logout yang membuka kotak ini. Di gambar, garisnya ditarik dari Main_Pembeli dengan angka 1 di kedua ujung.

Data akun disimpan di tiga tabel. tbl_admin menyimpan akun Admin dan bergaris ke Main_Admin. tbl_user menyimpan akun Pembeli, yaitu nama, email, dan password, dan bergaris ke Main_Pembeli. tbl_staff menyimpan akun pegawai lain beserta perannya dan bergaris ke Main_Gudang, Main_Kurir, Main_Kasir, dan Main_KepalaToko. Pada semua garis ini angka 1 ada di dekat menu dan * di dekat tabel, karena satu menu dipakai oleh banyak akun. tbl_staff juga bergaris ke tbl_karyawan dengan angka 1 di kedua ujung: satu akun staf milik tepat satu karyawan, dan satu karyawan punya paling banyak satu akun staf.

## 2. Bagian Admin

Main_Admin berisi sebelas tombol menu: Dashboard, Data Karyawan, Data Absensi Karyawan, Laporan Data Absensi Karyawan, Data Gaji Karyawan, Laporan Data Gaji Karyawan, Data Hak Akses, Data Kebijakan Perusahaan, Data Toko Cabang, Data Cuti Karyawan, dan Logout. Sepuluh tabel bergaris ke Main_Admin dengan angka 1 di dekat Main_Admin dan * di dekat tabel. Kesepuluh tabel itu adalah tbl_admin, tbl_karyawan, tbl_absensi, tbl_laporanAbsensi, tbl_gaji, tbl_laporanGaji, tbl_hakAkses, tbl_kebijakanPerusahaan, tbl_tokoCabang, dan tbl_cuti. Artinya Admin mengelola banyak baris data di setiap tabel itu.

Pusat bagian ini adalah tbl_karyawan, yang menyimpan biodata pegawai seperti NIK KTP, nama, tempat dan tanggal lahir, alamat, jabatan, tanggal masuk, dan nomor identitas toko tempatnya bekerja. Lima tabel menggantung padanya dengan hubungan satu ke banyak: tbl_absensi, tbl_gaji, tbl_cuti, tbl_laporanAbsensi, dan tbl_laporanGaji. Kelima tabel itu sama-sama menyimpan idKaryawan, yaitu nomor identitas pegawai pemiliknya. Satu karyawan bisa punya banyak catatan absensi, banyak catatan gaji, banyak pengajuan cuti, dan banyak laporan, tetapi setiap catatan hanya milik satu karyawan.

tbl_absensi menyimpan tanggal, jam masuk, jam pulang, durasi kerja, durasi lembur, dan status kehadiran. tbl_laporanAbsensi merangkumnya per termin menjadi total hadir, izin, sakit, alpa, serta total durasi kerja dan lembur. tbl_gaji menyimpan gaji pokok, tunjangan jabatan, tunjangan operasional, potongan, dan total gaji per periode. tbl_laporanGaji merangkumnya per termin. tbl_cuti menyimpan jenis cuti, alasan, tanggal mulai dan selesai, lama cuti, serta statusnya.

Dua hubungan lain di bagian ini berbeda angkanya. tbl_hakAkses bergaris ke tbl_karyawan dengan angka 1 di kedua ujung, jadi satu karyawan punya satu pengaturan hak akses. Pengaturan itu mencatat nama menu dan empat izin berupa ya atau tidak: lihat, tambah, ubah, dan hapus. tbl_tokoCabang bergaris ke tbl_karyawan dengan angka 1 di dekat toko dan * di dekat karyawan, jadi satu toko cabang mempekerjakan banyak karyawan, sedangkan satu karyawan hanya bekerja di satu toko. tbl_kebijakanPerusahaan berdiri sendiri, hanya bergaris ke Main_Admin, dan menyimpan judul, isi, tanggal berlaku, serta status kebijakan.

## 3. Bagian Kepala Gudang

Main_Gudang berisi tujuh tombol menu: Dashboard, Data Barang, Data Barang Masuk, Data Barang Keluar, Stock Opname, Data Restock Barang, dan Logout. Enam tabel bergaris ke Main_Gudang dengan angka 1 di dekat menu dan * di dekat tabel: tbl_barang, tbl_supplier, tbl_barangMasuk, tbl_barangKeluar, tbl_stockOpname, dan Rep_Stock_Barang_Gudang. tbl_staff juga bergaris ke sini sebagai akun Kepala Gudang.

Pusat bagian ini adalah tbl_barang, yang menyimpan kode barang, nama, jenis, kategori, dan jumlahnya. Tiga tabel menggantung padanya dengan hubungan satu ke banyak, dan ketiganya menyimpan kode_barang. tbl_barangMasuk mencatat setiap kedatangan barang, tbl_barangKeluar mencatat setiap pengeluaran barang, dan tbl_stockOpname mencatat setiap penghitungan ulang di gudang, lengkap dengan stok fisik, stok sistem, dan selisihnya. Satu jenis barang bisa masuk, keluar, dan dihitung ulang berkali-kali.

tbl_supplier menyimpan nama, alamat, dan nomor telepon pemasok. Ia bergaris ke tbl_barangMasuk dengan hubungan satu ke banyak: satu supplier bisa mengirim barang berkali-kali, dan setiap catatan barang masuk menyimpan kode supplier pengirimnya. Rep_Stock_Barang_Gudang adalah laporan stok gudang yang menyimpan tanggal awal dan akhir periode laporan. Ia bergaris ke tbl_stockOpname dengan hubungan satu ke banyak, karena satu laporan merangkum banyak hasil stock opname dalam periodenya.

## 4. Bagian Kurir

Main_Kurir berisi empat tombol menu: Dashboard, Pengiriman Barang, Riwayat Pengiriman, dan Logout. Dua tabel bergaris ke Main_Kurir dengan angka 1 di dekat menu dan * di dekat tabel, yaitu tbl_pengirimanBarang dan tbl_riwayatPengiriman. tbl_staff juga bergaris ke sini sebagai akun Kurir.

tbl_pengirimanBarang menyimpan satu tugas antar: nomor pesanan yang diantar, nomor kurir yang mengantar, alamat tujuan, tanggal, status, dan bukti pengiriman. Pekerjaannya antara lain ubah_status, upload_bukti, dan selesaikan_pengiriman. tbl_riwayatPengiriman bergaris ke tbl_pengirimanBarang dengan hubungan satu ke banyak. Satu pengiriman punya banyak catatan riwayat, misalnya saat barang dikemas, saat dibawa, dan saat diterima, dan setiap catatan menyimpan tanggal, status, dan nama penerima.

## 5. Bagian Kasir

Bagian Kasir disusun sedikit berbeda karena memakai pengatur. Main_Kasir berisi enam tombol menu: Dashboard, Data Transaksi Penjualan, Laporan Data Transaksi Penjualan, Data Pesanan Online, Laporan Data Pesanan Online, dan Logout. Main_Kasir tidak langsung bergaris ke tabel, tetapi ke empat pengatur, masing-masing dengan angka 1 di kedua ujung. Keempatnya adalah ControllerTransaksiPenjualan, ControllerLaporanTransaksiPenjualan, ControllerPesananOnline, dan ControllerLaporanPesananOnline. Satu tombol menu memanggil tepat satu pengatur.

Pengatur data berisi pekerjaan Cari, Tambah, Ubah, dan Hapus. Pengatur laporan berisi Cari, Ubah, Hapus, dan Cetak_Laporan. Setiap pengatur bergaris ke tabelnya dengan angka 1 di dekat pengatur dan * di dekat tabel, karena satu pengatur mengurus banyak baris data.

ControllerTransaksiPenjualan mengurus TableTransaksiPenjualan, yang menyimpan nomor transaksi, barang, jumlah, tanggal, dan total pembayaran. ControllerLaporanTransaksiPenjualan bergaris ke dua tabel. Yang pertama TableLaporanTransaksiPenjualan, berisi periode, total transaksi, dan total pendapatan. Yang kedua TableTransaksiPenjualan, karena laporan dihitung dari data transaksi itu. ControllerPesananOnline mengurus TablePesananOnline, yang menyimpan nomor pesanan, nama pelanggan, barang, jumlah, tanggal, dan status pesanan. ControllerLaporanPesananOnline mengurus TableLaporanPesananOnline, berisi periode, total pesanan, dan total pendapatan. tbl_staff juga bergaris ke Main_Kasir sebagai akun Kasir.

## 6. Bagian Kepala Toko

Main_KepalaToko berisi enam tombol menu: Dashboard, Data Stok Barang Display Toko, Laporan Data Stok Barang, Mengelola Data Permintaan Stok Barang Toko, Laporan Data Permintaan Stok Barang Toko, dan Logout. Di gambar, Main_KepalaToko bergaris ke Login, Dashboard, dan tbl_staff sebagai akun Kepala Toko. Tombol-tombol menunya membuka empat tabel yang berdiri di sebelahnya.

tblStokBarangDisplay menyimpan barang yang dipajang di toko: nama, kategori, harga, jumlah stok, dan lokasi rak. tblLaporanStokBarang merangkumnya per periode menjadi total jenis barang dan total stok. tblPermintaanStok menyimpan permintaan tambahan barang: barang yang diminta, jumlah, tanggal, dan status permintaan. Karena tabel ini menyimpan idBarang, setiap permintaan merujuk ke satu barang pajangan. tblLaporanPermintaan merangkum permintaan per periode menjadi total permintaan dan total barang yang diminta. Keempat tabel punya pekerjaan add, edit, dan delete. Tabel data juga punya search, dan tabel laporan punya cetak_laporan.

## 7. Bagian Pembeli

Main_Pembeli berisi enam tombol menu: Dashboard, Data Keranjang, Data Pembelian, Data Pembayaran, Status Pesanan, dan Logout. Lima tabel bergaris ke Main_Pembeli dengan angka 1 di dekat menu dan * di dekat tabel: tbl_user, tbl_produk, tbl_keranjang, tbl_pesanan, dan tbl_pembayaran.

Kelima tabel ini saling merujuk lewat nomor identitas yang disimpan di atributnya. tbl_produk menyimpan barang yang dijual secara online: nama, deskripsi, harga, dan stok. tbl_keranjang menyimpan idUser dan idProduk, jadi setiap isi keranjang mencatat siapa pembelinya dan barang apa yang dipilih, beserta jumlah dan subtotalnya. tbl_pesanan menyimpan idUser, alamat, tanggal, total harga, dan status, sehingga setiap pesanan tercatat milik satu pembeli. tbl_pembayaran menyimpan idPesanan, jumlah yang dibayar, metode, dan status, dengan pekerjaan prosesPembayaran dan konfirmasiPembayaran untuk membayar pesanan lalu memastikan pembayarannya diterima.

## 8. Gambaran keseluruhan

Semua bagian mengikuti pola yang sama. Pengguna masuk lewat Login, dibawa ke menu utama sesuai perannya, lalu menekan tombol menu untuk membuka tabel yang menjadi urusannya. Kasir mendapat satu langkah tambahan berupa pengatur di antara menu dan tabel. Di dalam setiap bagian, tabel saling terhubung lewat nomor identitas. Hubungan satu ke banyak paling sering muncul, misalnya satu karyawan dengan banyak absensi atau satu barang dengan banyak catatan barang masuk. Hubungan satu ke satu hanya dipakai bila sebuah data memang berpasangan tunggal, seperti satu karyawan dengan satu pengaturan hak akses.
