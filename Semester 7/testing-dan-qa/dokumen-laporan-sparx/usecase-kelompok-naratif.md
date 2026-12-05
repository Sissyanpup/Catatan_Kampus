# Penjelasan use case diagram sistem informasi minimarket (Kelompok 4)

## Cara membaca use case diagram

Dokumen ini menceritakan use case diagram sistem informasi minimarket milik Kelompok 4 dalam bentuk paragraf, dengan bahasa sehari-hari yang bisa dipahami orang tua maupun murid SMP. Hanya ada satu diagram, tetapi isinya mencakup semua orang yang memakai aplikasi.

Use case diagram menjawab dua pertanyaan: siapa saja yang memakai aplikasi, dan pekerjaan apa saja yang boleh dilakukan masing-masing. Orang yang memakai aplikasi digambar sebagai orang-orangan dan disebut aktor. Ada enam aktor. Admin, Kepala Gudang, dan Kurir berdiri di sisi kiri, sedangkan Kasir, Kepala Toko, dan Pembeli berdiri di sisi kanan. Di tengah ada kotak besar bertuliskan nama sistem. Di dalam kotak itu berjajar 32 oval, dan tiap oval adalah satu pekerjaan yang bisa dikerjakan lewat aplikasi, misalnya Login atau Mengelola Data Karyawan.

Garis lurus dari aktor ke sebuah oval artinya aktor itu boleh memakai pekerjaan tersebut. Garis ini tidak berpanah dan tidak menunjukkan urutan; ia hanya menyatakan izin. Aktor yang tidak bergaris ke sebuah oval berarti tidak bisa memakai pekerjaan itu. Bayangkan papan pengumuman di kantor yang mencantumkan nama pegawai beserta tugasnya: siapa memegang tugas apa sudah jelas tanpa perlu tahu cara mengerjakannya.

Banyak oval diawali kata Mengelola. Mengelola data artinya pengguna bisa melihat daftar, mencari, melihat rincian, menambah, mengubah, dan menghapus data. Mengelola laporan artinya pengguna bisa melihat rekap dalam jangka waktu tertentu, mencarinya, dan mencetaknya.

## 1. Pekerjaan bersama: Registrasi, Login, Dashboard, dan Logout

Empat oval dipakai bersama oleh lebih dari satu aktor. Tiga di antaranya, yaitu Login, Dashboard, dan Registrasi, berada di bagian atas kotak, sedangkan Logout berada di bagian paling bawah.

Registrasi adalah pendaftaran akun baru. Oval ini bergaris ke lima aktor: Kepala Gudang, Kurir, Kasir, Kepala Toko, dan Pembeli. Hanya Admin yang tidak bergaris ke Registrasi, artinya Admin tidak mendaftar lewat aplikasi.

Login, Dashboard, dan Logout bergaris ke keenam aktor. Login adalah cara masuk ke aplikasi dengan username dan password. Dashboard adalah halaman pertama yang muncul setelah berhasil masuk, berisi ringkasan informasi sesuai peran masing-masing. Logout adalah cara keluar dari aplikasi supaya akun tidak dipakai orang lain.

## 2. Admin

Admin berdiri di kiri atas dan mengurus segala hal tentang pegawai minimarket. Selain Login, Dashboard, dan Logout, Admin bergaris ke sembilan oval.

Mengelola Data Karyawan berarti mencatat biodata pegawai, seperti nama, alamat, jabatan, dan toko tempat ia bekerja. Mengelola Data Absensi Karyawan berarti mencatat kehadiran harian, termasuk jam masuk, jam pulang, dan lembur. Mengelola Laporan Data Absensi Karyawan merangkum kehadiran itu per jangka waktu, misalnya berapa hari seorang pegawai hadir, izin, sakit, atau alpa dalam sebulan.

Mengelola Data Gaji Karyawan berarti mencatat gaji tiap pegawai, mulai dari gaji pokok, tunjangan, sampai potongan. Mengelola Laporan Data Gaji Karyawan merangkum total gaji itu per jangka waktu. Mengelola Data Cuti Karyawan berarti mencatat pengajuan cuti beserta alasan, tanggal, dan statusnya.

Tiga oval sisanya mengatur hal di luar urusan harian pegawai. Mengelola Data Hak Akses menentukan menu apa saja yang boleh dibuka, ditambah, diubah, atau dihapus oleh tiap pegawai. Mengelola Data Kebijakan Perusahaan menyimpan aturan tertulis perusahaan beserta tanggal mulai berlakunya. Mengelola Data Toko Cabang mencatat daftar cabang minimarket, alamatnya, dan kepala tokonya.

## 3. Kepala Gudang

Kepala Gudang berdiri di sisi kiri, di bawah Admin, dan mengurus barang di gudang. Selain empat pekerjaan bersama, ia bergaris ke lima oval.

Mengelola Data Barang Masuk Gudang mencatat barang yang datang dari supplier, berapa jumlahnya, dan kapan datangnya. Mengelola Data Barang Keluar Gudang mencatat barang yang dikirim keluar dari gudang. Mengelola Data Stock Opname adalah kegiatan menghitung barang di gudang secara langsung, lalu membandingkannya dengan jumlah yang tercatat di aplikasi. Bila hasilnya berbeda, selisihnya ikut dicatat.

Mengelola Data Permintaan Barang ke Suplier mencatat pesanan barang yang diajukan gudang kepada supplier. Mengelola Laporan Data Stock Barang Gudang merangkum keadaan stok gudang dalam jangka waktu tertentu.

## 4. Kurir

Kurir berdiri di kiri bawah dan mengurus pengantaran pesanan. Di luar empat pekerjaan bersama, ia hanya bergaris ke dua oval.

Mengelola Data Pengiriman Barang mencatat pesanan yang harus diantar, alamat tujuannya, dan statusnya. Lewat pekerjaan ini Kurir bisa mengubah status pengiriman, mengunggah bukti bahwa barang sudah sampai, dan menandai pengiriman sebagai selesai. Mengelola Data Riwayat Pesanan menyimpan catatan pengiriman yang sudah berjalan, sehingga Kurir bisa mencari dan melihat kembali pengantaran sebelumnya.

## 5. Kasir

Kasir berdiri di kanan atas dan mengurus penjualan. Selain empat pekerjaan bersama, ia bergaris ke empat oval.

Mengelola Data Transaksi Penjualan mencatat setiap penjualan di toko, yaitu barang apa yang dibeli, berapa banyak, dan berapa yang dibayar. Mengelola Laporan Data Transaksi Penjualan merangkum semua transaksi itu per jangka waktu, termasuk jumlah transaksi dan total pendapatan.

Mengelola Data Pesanan Online mencatat pesanan yang masuk dari Pembeli lewat aplikasi, beserta statusnya. Mengelola Laporan Data Pesanan Online merangkum pesanan online per jangka waktu, termasuk jumlah pesanan dan total pendapatannya.

## 6. Kepala Toko

Kepala Toko berdiri di sisi kanan, di bawah Kasir, dan mengurus barang yang dipajang di toko. Selain empat pekerjaan bersama, ia bergaris ke empat oval.

Mengelola Data Stok Barang Display Toko mencatat barang yang dipajang di rak, harganya, letak raknya, dan sisa jumlahnya. Mengelola Laporan Data Stok Barang Display Toko merangkum keadaan barang pajangan itu per jangka waktu.

Mengelola Data Permintaan Stok Barang Toko dipakai ketika barang di rak menipis. Kepala Toko mengajukan permintaan tambahan barang, lengkap dengan nama barang, jumlah, dan tanggalnya, lalu status permintaan itu bisa dipantau. Mengelola Laporan Data Permintaan Stok Barang Toko merangkum semua permintaan itu per jangka waktu.

## 7. Pembeli

Pembeli berdiri di kanan bawah dan berbelanja lewat aplikasi. Empat oval miliknya berurutan seperti belanja sungguhan.

Mengelola Data Keranjang adalah tempat Pembeli mengumpulkan barang yang ingin dibeli, mengubah jumlahnya, atau mengeluarkannya lagi. Mengelola Data Pembelian mengubah isi keranjang menjadi pesanan, lengkap dengan alamat pengiriman dan total harga. Mengelola Data Pembayaran dipakai untuk membayar pesanan itu dan memastikan pembayarannya diterima. Mengelola Data Status Pesanan memungkinkan Pembeli memantau pesanannya, misalnya masih diproses, sedang diantar, atau sudah sampai.

## 8. Urutan pemakaian aplikasi

Meski use case diagram tidak menggambar urutan, cara pemakaiannya sama untuk hampir semua aktor. Pengguna baru mendaftar lewat Registrasi, kecuali Admin. Setelah punya akun, pengguna masuk lewat Login dan langsung dibawa ke Dashboard. Dari sana ia memilih pekerjaan yang menjadi bagiannya, misalnya Kasir mencatat transaksi penjualan atau Kurir memperbarui status pengiriman. Ketika selesai, pengguna menekan Logout untuk keluar.
