# Rincian Class Diagram Sistem Informasi Minimarket (Admin)

Nama operasi diambil dari sequence diagram di file `AllDiagram`. Isi atribut adalah usulan.

Catatan: sequence diagram laporan di `AllDiagram` masih memakai lifeline `tbl_absensi` / `tbl_gaji` dan parameter `idAbsensi` / `idGaji`, jadi belum sama dengan `tbl_laporan_absensi` / `tbl_laporan_gaji` di sini.

Semua atribut `private (-)`, semua operasi `public (+)`.

## 1. Tabel (class entity, stereotype `entity` atau `table`)

### 1.1 tbl_admin

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idAdmin | string | PK |
| 2 | username | string |  |
| 3 | password | string |  |
| 4 | role | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getAdminByUsername() | username | tbl_admin |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`filterRowTableAdminByUsername(username)` : void

### 1.2 tbl_karyawan

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idKaryawan | string | PK |
| 2 | idToko | string | FK tbl_toko |
| 3 | nikKtp | string |  |
| 4 | namaKaryawan | string |  |
| 5 | tempatLahir | string |  |
| 6 | tanggalLahir | date |  |
| 7 | jenisKelamin | string |  |
| 8 | agama | string |  |
| 9 | statusPernikahan | string |  |
| 10 | alamat | string |  |
| 11 | noTelepon | string |  |
| 12 | email | string |  |
| 13 | jabatan | string |  |
| 14 | tanggalMasuk | date |  |
| 15 | status | string | Aktif / Nonaktif |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getJumlahKaryawan() | - | int |
| getDataKaryawan() | - | tbl_karyawan |
| getDataKaryawanByKeyword() | keyword | tbl_karyawan |
| getDetailDataKaryawan() | idKaryawan | tbl_karyawan |
| insertDataKaryawan() | dataKaryawan | boolean |
| getDataKaryawan() | idKaryawan | tbl_karyawan |
| updateDataKaryawan() | idKaryawan, dataKaryawan | boolean |
| deleteDataKaryawan() | idKaryawan | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableKaryawan()`, `countRowTableKaryawan()`, `filterDataKaryawan(keyword)`, `filterDataKaryawanById(idKaryawan)`, `insertRowTableKaryawan(dataKaryawan)`, `updateRowTableKaryawan(idKaryawan, dataKaryawan)`, `deleteRowTableKaryawan(idKaryawan)` : void

### 1.3 tbl_toko

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idToko | string | PK |
| 2 | namaToko | string |  |
| 3 | alamat | string |  |
| 4 | kota | string |  |
| 5 | kepalaToko | string |  |
| 6 | noTelepon | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataTokoCabang() | - | tbl_toko |
| getDataTokoCabangByKeyword() | keyword | tbl_toko |
| getJumlahToko() | - | int |
| getDetailDataTokoCabang() | idToko | tbl_toko |
| insertDataTokoCabang() | dataTokoCabang | boolean |
| getDataTokoCabang() | idToko | tbl_toko |
| updateDataTokoCabang() | idToko, dataTokoCabang | boolean |
| deleteDataTokoCabang() | idToko | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableToko()`, `filterDataTokoCabang(keyword)`, `countRowTableToko()`, `filterDataTokoCabangById(idToko)`, `insertRowTableToko(dataTokoCabang)`, `updateRowTableToko(idToko, dataTokoCabang)`, `deleteRowTableToko(idToko)` : void

### 1.4 tbl_absensi

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idAbsensi | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | tanggal | date |  |
| 4 | jamMasuk | time |  |
| 5 | jamPulang | time |  |
| 6 | durasiKerja | time |  |
| 7 | durasiLembur | time |  |
| 8 | statusKehadiran | string | Hadir / Izin / Sakit / Alpa |
| 9 | keterangan | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataAbsensiKaryawan() | - | tbl_absensi |
| getAbsensiHariIni() | tanggal | tbl_absensi |
| getDataAbsensiKaryawanByKeyword() | keyword | tbl_absensi |
| getDetailDataAbsensiKaryawan() | idAbsensi | tbl_absensi |
| insertDataAbsensiKaryawan() | dataAbsensiKaryawan | boolean |
| getDataAbsensiKaryawan() | idAbsensi | tbl_absensi |
| updateDataAbsensiKaryawan() | idAbsensi, dataAbsensiKaryawan | boolean |
| deleteDataAbsensiKaryawan() | idAbsensi | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableAbsensi()`, `filterRowTableAbsensiByTanggal(tanggal)`, `filterDataAbsensiKaryawan(keyword)`, `filterDataAbsensiKaryawanById(idAbsensi)`, `insertRowTableAbsensi(dataAbsensiKaryawan)`, `updateRowTableAbsensi(idAbsensi, dataAbsensiKaryawan)`, `deleteRowTableAbsensi(idAbsensi)` : void

### 1.5 tbl_gaji

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idGaji | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | periode | string | dasar filter termin |
| 4 | tanggalGaji | date |  |
| 5 | gajiPokok | double |  |
| 6 | tunjanganJabatan | double |  |
| 7 | tunjanganOperasional | double |  |
| 8 | potongan | double |  |
| 9 | totalGaji | double | dipakai Dashboard |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataGajiKaryawan() | - | tbl_gaji |
| getTotalGaji() | - | double |
| getDataGajiKaryawanByKeyword() | keyword | tbl_gaji |
| getDetailDataGajiKaryawan() | idGaji | tbl_gaji |
| insertDataGajiKaryawan() | dataGajiKaryawan | boolean |
| getDataGajiKaryawan() | idGaji | tbl_gaji |
| updateDataGajiKaryawan() | idGaji, dataGajiKaryawan | boolean |
| deleteDataGajiKaryawan() | idGaji | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableGaji()`, `sumRowTableGaji()`, `filterDataGajiKaryawan(keyword)`, `filterDataGajiKaryawanById(idGaji)`, `insertRowTableGaji(dataGajiKaryawan)`, `updateRowTableGaji(idGaji, dataGajiKaryawan)`, `deleteRowTableGaji(idGaji)` : void

### 1.6 tbl_cuti

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idCuti | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | jenisCuti | string |  |
| 4 | tanggalMulai | date |  |
| 5 | tanggalSelesai | date |  |
| 6 | lamaCuti | int |  |
| 7 | alasan | string |  |
| 8 | status | string | Menunggu / Disetujui / Ditolak |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataCutiKaryawan() | - | tbl_cuti |
| getDataCutiKaryawanByKeyword() | keyword | tbl_cuti |
| getDetailDataCutiKaryawan() | idCuti | tbl_cuti |
| insertDataCutiKaryawan() | dataCutiKaryawan | boolean |
| getDataCutiKaryawan() | idCuti | tbl_cuti |
| updateDataCutiKaryawan() | idCuti, dataCutiKaryawan | boolean |
| deleteDataCutiKaryawan() | idCuti | boolean |
| updateDisetujuiDataCutiKaryawan() | idCuti, status | boolean |
| updateDitolakDataCutiKaryawan() | idCuti, status | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableCuti()`, `filterDataCutiKaryawan(keyword)`, `filterDataCutiKaryawanById(idCuti)`, `insertRowTableCuti(dataCutiKaryawan)`, `updateRowTableCuti(idCuti, dataCutiKaryawan)`, `deleteRowTableCuti(idCuti)`, `updateRowTableCuti(idCuti, status)` : void

### 1.7 tbl_hak_akses

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idHakAkses | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | namaMenu | string |  |
| 4 | lihat | boolean |  |
| 5 | tambah | boolean |  |
| 6 | ubah | boolean |  |
| 7 | hapus | boolean |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataHakAkses() | - | tbl_hak_akses |
| getDataHakAksesByKeyword() | keyword | tbl_hak_akses |
| getDetailDataHakAkses() | idHakAkses | tbl_hak_akses |
| insertDataHakAkses() | dataHakAkses | boolean |
| getDataHakAkses() | idHakAkses | tbl_hak_akses |
| updateDataHakAkses() | idHakAkses, dataHakAkses | boolean |
| deleteDataHakAkses() | idHakAkses | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableHakAkses()`, `filterDataHakAkses(keyword)`, `filterDataHakAksesById(idHakAkses)`, `insertRowTableHakAkses(dataHakAkses)`, `updateRowTableHakAkses(idHakAkses, dataHakAkses)`, `deleteRowTableHakAkses(idHakAkses)` : void

### 1.8 tbl_kebijakan

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idKebijakan | string | PK |
| 2 | judulKebijakan | string |  |
| 3 | isiKebijakan | string |  |
| 4 | tanggalBerlaku | date |  |
| 5 | status | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getDataKebijakanPerusahaan() | - | tbl_kebijakan |
| getDataKebijakanPerusahaanByKeyword() | keyword | tbl_kebijakan |
| getDetailDataKebijakanPerusahaan() | idKebijakan | tbl_kebijakan |
| insertDataKebijakanPerusahaan() | dataKebijakanPerusahaan | boolean |
| getDataKebijakanPerusahaan() | idKebijakan | tbl_kebijakan |
| updateDataKebijakanPerusahaan() | idKebijakan, dataKebijakanPerusahaan | boolean |
| deleteDataKebijakanPerusahaan() | idKebijakan | boolean |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableKebijakan()`, `filterDataKebijakanPerusahaan(keyword)`, `filterDataKebijakanPerusahaanById(idKebijakan)`, `insertRowTableKebijakan(dataKebijakanPerusahaan)`, `updateRowTableKebijakan(idKebijakan, dataKebijakanPerusahaan)`, `deleteRowTableKebijakan(idKebijakan)` : void

### 1.9 tbl_laporan_absensi

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idLaporanAbsensi | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | termin | string | periode laporan |
| 4 | tanggalLaporan | date |  |
| 5 | totalHadir | int |  |
| 6 | totalIzin | int |  |
| 7 | totalSakit | int |  |
| 8 | totalAlpa | int |  |
| 9 | totalDurasiKerja | int | dalam jam |
| 10 | totalDurasiLembur | int | dalam jam |
| 11 | keterangan | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getLaporanDataAbsensiKaryawan() | - | tbl_laporan_absensi |
| getLaporanDataAbsensiKaryawanByKeyword() | keyword | tbl_laporan_absensi |
| getDetailLaporanDataAbsensiKaryawan() | idLaporanAbsensi | tbl_laporan_absensi |
| getLaporanDataAbsensiKaryawanByTermin() | termin | tbl_laporan_absensi |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableLaporanAbsensi()`, `filterLaporanDataAbsensiKaryawan(keyword)`, `filterLaporanDataAbsensiKaryawanById(idLaporanAbsensi)`, `filterLaporanDataAbsensiKaryawanByTermin(termin)` : void

### 1.10 tbl_laporan_gaji

**Atribut**

| No | Atribut | Tipe | Keterangan |
|---|---|---|---|
| 1 | idLaporanGaji | string | PK |
| 2 | idKaryawan | string | FK tbl_karyawan |
| 3 | termin | string | periode laporan |
| 4 | tanggalLaporan | date |  |
| 5 | totalGajiPokok | double |  |
| 6 | totalTunjangan | double |  |
| 7 | totalPotongan | double |  |
| 8 | totalGaji | double |  |
| 9 | keterangan | string |  |

**Operasi (dipanggil Controller)**

| Operasi | Parameter | Return |
|---|---|---|
| getLaporanDataGajiKaryawan() | - | tbl_laporan_gaji |
| getLaporanDataGajiKaryawanByKeyword() | keyword | tbl_laporan_gaji |
| getDetailLaporanDataGajiKaryawan() | idLaporanGaji | tbl_laporan_gaji |
| getLaporanDataGajiKaryawanByTermin() | termin | tbl_laporan_gaji |

**Operasi internal (self-message di sequence, boleh dibuat `private`; jika begitu ubah tandanya jadi -)**

`selectAllRowTableLaporanGaji()`, `filterLaporanDataGajiKaryawan(keyword)`, `filterLaporanDataGajiKaryawanById(idLaporanGaji)`, `filterLaporanDataGajiKaryawanByTermin(termin)` : void

## 2. Controller (class control)

### 2.1 ControlLogin

UI: `LoginPage` ; Tabel: tbl_admin

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | bukaFormLogin() | - | void |
| 2 | validasiLogin() | username, password | boolean |

### 2.2 ControlDashboard

UI: `UIDashboard` ; Tabel: tbl_toko, tbl_karyawan, tbl_gaji, tbl_absensi

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getInformasiDashboard() | - | void |

### 2.3 ControlLogout

UI: `UILogout` ; Tabel: -

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | mintaKonfirmasiLogout() | - | void |
| 2 | logout() | - | boolean |
| 3 | hapusSession() | - | void |
| 4 | batalLogout() | - | void |

### 2.4 ControlKelolaDataKaryawan

UI: `UIDataKaryawan` ; Tabel: tbl_karyawan

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataKaryawan() | - | tbl_karyawan |
| 2 | cariDataKaryawan() | keyword | tbl_karyawan |
| 3 | getDetailDataKaryawan() | idKaryawan | tbl_karyawan |
| 4 | bukaFormAddData() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataKaryawan() | dataKaryawan | boolean |
| 7 | getDataKaryawan() | idKaryawan | tbl_karyawan |
| 8 | ubahDataKaryawan() | idKaryawan, dataKaryawan | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataKaryawan() | idKaryawan | boolean |

### 2.5 ControlKelolaDataAbsensiKaryawan

UI: `UIDataAbsensiKaryawan` ; Tabel: tbl_absensi

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataAbsensiKaryawan() | - | tbl_absensi |
| 2 | cariDataAbsensiKaryawan() | keyword | tbl_absensi |
| 3 | getDetailDataAbsensiKaryawan() | idAbsensi | tbl_absensi |
| 4 | bukaFormAbsensiKaryawan() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataAbsensiKaryawan() | dataAbsensiKaryawan | boolean |
| 7 | getDataAbsensiKaryawan() | idAbsensi | tbl_absensi |
| 8 | ubahDataAbsensiKaryawan() | idAbsensi, dataAbsensiKaryawan | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataAbsensiKaryawan() | idAbsensi | boolean |

### 2.6 ControlKelolaLaporanDataAbsensiKaryawan

UI: `UILaporanDataAbsensiKaryawan` ; Tabel: tbl_laporan_absensi

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getLaporanDataAbsensiKaryawan() | - | tbl_laporan_absensi |
| 2 | cariLaporanDataAbsensiKaryawan() | keyword | tbl_laporan_absensi |
| 3 | getDetailLaporanDataAbsensiKaryawan() | idLaporanAbsensi | tbl_laporan_absensi |
| 4 | bukaFormTermin() | - | void |
| 5 | mintaKonfirmasiCetakData() | - | void |
| 6 | cetakLaporanDataAbsensiKaryawan() | termin | boolean |
| 7 | downloadLaporanDataAbsensiKaryawan() | termin | boolean |
| 8 | bukaFormShare() | - | void |
| 9 | shareLaporanDataAbsensiKaryawan() | termin, tujuan | boolean |
| 10 | batalShare() | - | void |

### 2.7 ControlKelolaDataGajiKaryawan

UI: `UIDataGajiKaryawan` ; Tabel: tbl_gaji

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataGajiKaryawan() | - | tbl_gaji |
| 2 | cariDataGajiKaryawan() | keyword | tbl_gaji |
| 3 | getDetailDataGajiKaryawan() | idGaji | tbl_gaji |
| 4 | bukaFormAddData() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataGajiKaryawan() | dataGajiKaryawan | boolean |
| 7 | getDataGajiKaryawan() | idGaji | tbl_gaji |
| 8 | ubahDataGajiKaryawan() | idGaji, dataGajiKaryawan | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataGajiKaryawan() | idGaji | boolean |

### 2.8 ControlKelolaLaporanDataGajiKaryawan

UI: `UILaporanDataGajiKaryawan` ; Tabel: tbl_laporan_gaji

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getLaporanDataGajiKaryawan() | - | tbl_laporan_gaji |
| 2 | cariLaporanDataGajiKaryawan() | keyword | tbl_laporan_gaji |
| 3 | getDetailLaporanDataGajiKaryawan() | idLaporanGaji | tbl_laporan_gaji |
| 4 | bukaFormTermin() | - | void |
| 5 | mintaKonfirmasiCetakData() | - | void |
| 6 | cetakLaporanDataGajiKaryawan() | termin | boolean |
| 7 | downloadLaporanDataGajiKaryawan() | termin | boolean |
| 8 | bukaFormShare() | - | void |
| 9 | shareLaporanDataGajiKaryawan() | termin, tujuan | boolean |
| 10 | batalShare() | - | void |

### 2.9 ControlKelolaDataHakAkses

UI: `UIDataHakAkses` ; Tabel: tbl_hak_akses

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataHakAkses() | - | tbl_hak_akses |
| 2 | cariDataHakAkses() | keyword | tbl_hak_akses |
| 3 | getDetailDataHakAkses() | idHakAkses | tbl_hak_akses |
| 4 | bukaFormPilihDataKaryawan() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataHakAkses() | dataHakAkses | boolean |
| 7 | getDataHakAkses() | idHakAkses | tbl_hak_akses |
| 8 | ubahDataHakAkses() | idHakAkses, dataHakAkses | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataHakAkses() | idHakAkses | boolean |

### 2.10 ControlKelolaDataKebijakanPerusahaan

UI: `UIDataKebijakanPerusahaan` ; Tabel: tbl_kebijakan

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataKebijakanPerusahaan() | - | tbl_kebijakan |
| 2 | cariDataKebijakanPerusahaan() | keyword | tbl_kebijakan |
| 3 | getDetailDataKebijakanPerusahaan() | idKebijakan | tbl_kebijakan |
| 4 | bukaFormAddData() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataKebijakanPerusahaan() | dataKebijakanPerusahaan | boolean |
| 7 | getDataKebijakanPerusahaan() | idKebijakan | tbl_kebijakan |
| 8 | ubahDataKebijakanPerusahaan() | idKebijakan, dataKebijakanPerusahaan | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataKebijakanPerusahaan() | idKebijakan | boolean |

### 2.11 ControlKelolaDataTokoCabang

UI: `UIDataTokoCabang` ; Tabel: tbl_toko

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataTokoCabang() | - | tbl_toko |
| 2 | cariDataTokoCabang() | keyword | tbl_toko |
| 3 | getDetailDataTokoCabang() | idToko | tbl_toko |
| 4 | bukaFormAddData() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataTokoCabang() | dataTokoCabang | boolean |
| 7 | getDataTokoCabang() | idToko | tbl_toko |
| 8 | ubahDataTokoCabang() | idToko, dataTokoCabang | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataTokoCabang() | idToko | boolean |

### 2.12 ControlKelolaDataCutiKaryawan

UI: `UIDataCutiKaryawan` ; Tabel: tbl_cuti

| No | Operasi | Parameter | Return |
|---|---|---|---|
| 1 | getDataCutiKaryawan() | - | tbl_cuti |
| 2 | cariDataCutiKaryawan() | keyword | tbl_cuti |
| 3 | getDetailDataCutiKaryawan() | idCuti | tbl_cuti |
| 4 | bukaFormAddData() | - | void |
| 5 | mintaKonfirmasiSimpanData() | - | void |
| 6 | tambahDataCutiKaryawan() | dataCutiKaryawan | boolean |
| 7 | getDataCutiKaryawan() | idCuti | tbl_cuti |
| 8 | ubahDataCutiKaryawan() | idCuti, dataCutiKaryawan | boolean |
| 9 | mintaKonfirmasiHapusData() | - | void |
| 10 | hapusDataCutiKaryawan() | idCuti | boolean |
| 11 | mintaKonfirmasiApproveData() | - | void |
| 12 | approveDataCutiKaryawan() | idCuti | boolean |
| 13 | mintaKonfirmasiRejectData() | - | void |
| 14 | rejectDataCutiKaryawan() | idCuti | boolean |

## 3. Relasi

### Antar tabel (association)

| Dari | Multiplicity | Ke |
|---|---|---|
| tbl_toko | 1 — 0..* | tbl_karyawan |
| tbl_karyawan | 1 — 0..* | tbl_absensi |
| tbl_karyawan | 1 — 0..* | tbl_gaji |
| tbl_karyawan | 1 — 0..* | tbl_cuti |
| tbl_karyawan | 1 — 0..* | tbl_hak_akses |
| tbl_karyawan | 1 — 0..* | tbl_laporan_absensi |
| tbl_karyawan | 1 — 0..* | tbl_laporan_gaji |

Dependency `«merekap»`: `tbl_laporan_absensi` → `tbl_absensi`, dan `tbl_laporan_gaji` → `tbl_gaji`.

`tbl_admin` dan `tbl_kebijakan` tidak punya FK, cukup terhubung ke controller-nya.

### Boundary → Control → Entity (dependency)

| Boundary | Controller | Entity |
|---|---|---|
| LoginPage | ControlLogin | tbl_admin |
| UIDashboard | ControlDashboard | tbl_toko, tbl_karyawan, tbl_gaji, tbl_absensi |
| UILogout | ControlLogout | - |
| UIDataKaryawan | ControlKelolaDataKaryawan | tbl_karyawan |
| UIDataAbsensiKaryawan | ControlKelolaDataAbsensiKaryawan | tbl_absensi |
| UILaporanDataAbsensiKaryawan | ControlKelolaLaporanDataAbsensiKaryawan | tbl_laporan_absensi |
| UIDataGajiKaryawan | ControlKelolaDataGajiKaryawan | tbl_gaji |
| UILaporanDataGajiKaryawan | ControlKelolaLaporanDataGajiKaryawan | tbl_laporan_gaji |
| UIDataHakAkses | ControlKelolaDataHakAkses | tbl_hak_akses |
| UIDataKebijakanPerusahaan | ControlKelolaDataKebijakanPerusahaan | tbl_kebijakan |
| UIDataTokoCabang | ControlKelolaDataTokoCabang | tbl_toko |
| UIDataCutiKaryawan | ControlKelolaDataCutiKaryawan | tbl_cuti |

`UIMainMenu` terhubung ke semua class UI di atas kecuali `LoginPage`.
