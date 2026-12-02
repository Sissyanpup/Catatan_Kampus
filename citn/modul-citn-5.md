# Rangkuman Modul 5: Number Systems (Cisco ITN)

Sumber: catatan OCR `modul50-53.md` (diambil 2 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Calculate numbers between decimal, binary, and hexadecimal systems.

| Topic                         | Topic Objective                                           |
| ----------------------------- | --------------------------------------------------------- |
| 5.1 Binary Number System      | Menghitung konversi antara sistem decimal dan binary      |
| 5.2 Hexadecimal Number System | Menghitung konversi antara sistem decimal dan hexadecimal |

---

## 5.0 Introduction

Alamat IPv4 sebuah komputer dalam **binary**: `11000000.10101000.00001010.00001010`. Alamat yang sama dalam **dotted decimal**: `192.168.10.10`. Dotted decimal jauh lebih mudah dibaca manusia.

- Alamat **IPv4** panjangnya **32 bit**.
- Alamat **IPv6** panjangnya **128 bit**. Agar lebih mudah dikelola, IPv6 memakai sistem **hexadecimal** (angka 0 sampai 9 dan huruf A sampai F).

Sebagai network administrator, kamu harus bisa:

- Mengonversi binary ke dotted decimal dan sebaliknya.
- Mengonversi dotted decimal ke hexadecimal dan sebaliknya. Konversi ini tetap butuh kemampuan binary.

Modul ini punya aktivitas **Binary Game** untuk latihan.

---

## 5.1 Binary Number System

### 5.1.1 Binary and IPv4 Addresses

- **Binary** adalah sistem bilangan yang hanya terdiri dari digit **0 dan 1**, disebut **bits**.
- **Decimal** terdiri dari 10 digit, yaitu **0 sampai 9**.
- Host, server, dan network device memakai **binary addressing**, khususnya binary IPv4 address, untuk saling mengenali.

Struktur alamat IPv4:

- Satu alamat = **32 bit**, dibagi menjadi empat bagian yang disebut **octet**.
- Setiap octet = **8 bit (1 byte)**, dipisahkan titik.

Binary cocok untuk host dan network device, tetapi sulit untuk manusia. Karena itu IPv4 biasanya ditulis dalam **dotted decimal notation**.

Topologi contoh pada gambar:

| Perangkat / jaringan            | Binary                                    | Dotted decimal     |
| ------------------------------- | ----------------------------------------- | ------------------ |
| LAN A network address           | `11000000.10101000.00001010.00000000 /24` | `192.168.10.0 /24` |
| R1 G0/0/0 (default gateway PC1) | `11000000.10101000.00001010.00000001`     | `192.168.10.1`     |
| PC1                             | `11000000.10101000.00001010.00001010`     | `192.168.10.10`    |
| LAN B network address           | `11000000.10101000.00001011.00000000 /24` | `192.168.11.0 /24` |
| R1 G0/0/1 (default gateway PC2) | `11000000.10101000.00001011.00000001`     | `192.168.11.1`     |
| PC2                             | `11000000.10101000.00001011.00001010`     | `192.168.11.10`    |
| Alamat R1 ke arah internet      | `11010001.10100101.11001000.11100001`     | `209.165.200.225`  |

Untuk memahami network addressing dengan baik, kamu perlu terampil mengonversi antara **base 2 (binary)** dan **base 10 (decimal)**.

### 5.1.2 Video: Converting Between Binary and Decimal Numbering Systems

Isi video menurut daftar di halaman (isi videonya sendiri tidak terekam):

- Positional notation review
- Powers of 10 review
- Decimal (base 10) numbering review
- Binary (base 2) numbering review
- Convert an IP address in binary to decimal numbering

### 5.1.3 Binary Positional Notation

**Positional notation** berarti nilai sebuah digit bergantung pada **posisi** digit itu dalam deretan angka.

**Decimal positional notation (base 10)**

| Radix              | 10   | 10   | 10   | 10   |
| ------------------ | ---- | ---- | ---- | ---- |
| Position in Number | 3    | 2    | 1    | 0    |
| Calculate          | 10^3 | 10^2 | 10^1 | 10^0 |
| Position value     | 1000 | 100  | 10   | 1    |

Arti setiap baris:

1. **Radix** adalah basis bilangan. Decimal berbasis 10, jadi radix-nya 10.
2. **Position in number** dihitung dari kanan ke kiri mulai 0 (posisi ke-1), 1 (posisi ke-2), dan seterusnya. Angka ini juga menjadi **eksponen**.
3. **Calculate**: radix dipangkatkan dengan eksponen posisinya. Catatan: **n^0 = 1**.
4. **Position value**: satuan ribuan, ratusan, puluhan, dan satuan.

Contoh decimal 1234:

|                       | Thousands | Hundreds | Tens   | Ones      |
| --------------------- | --------- | -------- | ------ | --------- |
| Positional Value      | 1000      | 100      | 10     | 1         |
| Decimal Number (1234) | 1         | 2        | 3      | 4         |
| Calculate             | 1 x 1000  | 2 x 100  | 3 x 10 | 4 x 1     |
| Add them up           | 1000      | + 200    | + 30   | + 4       |
| **Result**            |           |          |        | **1.234** |

**Binary positional notation (base 2)**

| Radix              | 2       | 2      | 2      | 2      | 2     | 2     | 2     | 2     |
| ------------------ | ------- | ------ | ------ | ------ | ----- | ----- | ----- | ----- |
| Position in Number | 7       | 6      | 5      | 4      | 3     | 2     | 1     | 0     |
| Calculate          | 2^7     | 2^6    | 2^5    | 2^4    | 2^3   | 2^2   | 2^1   | 2^0   |
| **Position value** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |

Baris position value pada binary mewakili satuan ones, twos, fours, eights, dan seterusnya.

Contoh `11000000` = **192**:

| Positional Value         | 128     | 64   | 32   | 16   | 8   | 4   | 2   | 1   |
| ------------------------ | ------- | ---- | ---- | ---- | --- | --- | --- | --- |
| Binary Number (11000000) | 1       | 1    | 0    | 0    | 0   | 0   | 0   | 0   |
| Calculate                | 1x128   | 1x64 | 0x32 | 0x16 | 0x8 | 0x4 | 0x2 | 0x1 |
| Add Them Up              | 128     | + 64 | + 0  | + 0  | + 0 | + 0 | + 0 | + 0 |
| **Result**               | **192** |      |      |      |     |     |     |     |

Kalau binary-nya `10101000`, hasilnya **168**.

> **Hafalkan:** 128, 64, 32, 16, 8, 4, 2, 1. Hampir semua soal konversi di modul ini cukup memakai deret ini.

### Kuis 5.1.4 (Check Your Understanding)

| No  | Pertanyaan                                                                      | Jawaban                                 | Cara cek                                                     |
| --- | ------------------------------------------------------------------------------- | --------------------------------------- | ------------------------------------------------------------ |
| 1   | Which is the binary equivalent to the 192.168.11.10 IP address?                 | **11000000.10101000.00001011.00001010** | 192 = 11000000, 168 = 10101000, 11 = 00001011, 10 = 00001010 |
| 2   | Which of the following is the binary equivalent to the 172.16.31.30 IP address? | **10101100.00010000.00011111.00011110** | 172 = 10101100, 16 = 00010000, 31 = 00011111, 30 = 00011110  |

Pengecoh yang perlu diwaspadai:

- Soal 1: `...00001010.00001011` membalik octet ketiga dan keempat (192.168.10.11). `11000000.11000000...` mengulang 192 di octet kedua.
- Soal 2: `10101000` di octet pertama adalah 168, bukan 172. `00011110` di octet ketiga adalah 30, bukan 31.

Nilai yang terekam: percobaan pertama **0%**, percobaan kedua **100%**.

### 5.1.5 Convert Binary to Decimal

Langkahnya:

1. Bagi alamat IPv4 binary menjadi **empat octet 8 bit**.
2. Terapkan binary positional value pada setiap octet, lalu jumlahkan.

Contoh: `11000000.10101000.00001011.00001010`

| Octet | Binary   | Bit bernilai 1 | Decimal |
| ----- | -------- | -------------- | ------- |
| 1     | 11000000 | 128 + 64       | **192** |
| 2     | 10101000 | 128 + 32 + 8   | **168** |
| 3     | 00001011 | 8 + 2 + 1      | **11**  |
| 4     | 00001010 | 8 + 2          | **10**  |

Hasil: **192.168.11.10**.

### 5.1.6 Activity: Binary to Decimal Conversions

Alat latihan konversi 8-bit binary ke decimal. Cisco menyarankan berlatih sampai bisa mengonversi tanpa salah. Contoh soal yang terekam: bit `11110110`. Jawabannya tidak terekam. Hasil hitungan saya: 128 + 64 + 32 + 16 + 4 + 2 = **246**.

### 5.1.7 Decimal to Binary Conversion

Alat bantunya tetap **binary positional value table**. Mulai dari posisi 128, bergerak dari kiri ke kanan sampai posisi 1. Di setiap posisi, tanyakan:

**Apakah nilai octet (n) sama dengan atau lebih besar dari positional value ini?**

- **Tidak**: tulis **0** di posisi itu.
- **Ya**: tulis **1** di posisi itu, lalu **kurangi** n dengan positional value tersebut. Sisa pengurangan dibawa ke posisi berikutnya.

Bit di posisi 128 disebut **most-significant bit** atau **high-order bit**.

### 5.1.8 Decimal to Binary Conversion Example

Contoh: **192.168.10.11**

**Octet 1 = 192**

| Posisi      | n   | n >= posisi? | Bit | Sisa |
| ----------- | --- | ------------ | --- | ---- |
| 128         | 192 | Ya           | 1   | 64   |
| 64          | 64  | Ya           | 1   | 0    |
| 32 sampai 1 | 0   | Tidak        | 0   | 0    |

Hasil: `11000000`.

**Octet 2 = 168**

| Posisi  | n   | n >= posisi? | Bit | Sisa |
| ------- | --- | ------------ | --- | ---- |
| 128     | 168 | Ya           | 1   | 40   |
| 64      | 40  | Tidak        | 0   | 40   |
| 32      | 40  | Ya           | 1   | 8    |
| 16      | 8   | Tidak        | 0   | 8    |
| 8       | 8   | Ya           | 1   | 0    |
| 4, 2, 1 | 0   | Tidak        | 0   | 0    |

Hasil: `10101000`.

**Octet 3 = 10 dan Octet 4 = 11**

Untuk angka kecil, pengurangan bisa dilewati:

- 10 = 8 + 2, jadi `00001010`.
- 11 = 8 + 2 + 1, jadi `00001011`.

Hasil lengkap: **11000000.10101000.00001010.00001011**.

Rincian per langkah octet 2 di atas saya susun dari aturan 5.1.7. OCR hanya merekam langkah 1 animasinya (192 >= 128, sisa 64).

### 5.1.9 Activity: Decimal to Binary Conversions

Alat latihan konversi decimal ke 8-bit binary. Contoh soal yang terekam: **21**. Hasil hitungan saya: 16 + 4 + 1 = `00010101`.

### 5.1.10 Activity: Binary Game

Cara seru untuk belajar binary. Link: `https://learningnetwork.cisco.com/docs/DOC-1803`. Untuk membukanya kamu harus login ke cisco.com. Ada juga berbagai binary game gratis di app store, cari "binary game".

### 5.1.11 IPv4 Addresses

Router dan komputer hanya memahami binary, sedangkan manusia bekerja dengan decimal.

| Tampilan                   | Contoh                                                                                                 |
| -------------------------- | ------------------------------------------------------------------------------------------------------ |
| **Dotted Decimal Address** | `192.168.10.10`, alamat IP yang diberikan ke komputer                                                  |
| **Octets**                 | `192 . 168 . 10 . 10` = `11000000 10101000 00001010 00001010`                                          |
| **32-bit Address**         | Komputer menyimpan alamat sebagai **satu aliran data 32 bit** utuh: `11000000101010000000101000001010` |

---

## 5.2 Hexadecimal Number System

### 5.2.1 Hexadecimal and IPv6 Addresses

Untuk memahami IPv6, kamu harus bisa mengonversi hexadecimal ke decimal dan sebaliknya.

- Decimal adalah sistem **base 10**, hexadecimal adalah sistem **base 16**.
- Hexadecimal memakai digit **0 sampai 9** dan huruf **A sampai F**.
- Binary dan hexadecimal cocok dipakai bersama karena **satu digit hex mewakili empat bit**.
- Di networking, hexadecimal dipakai untuk menulis **IPv6 address** dan **Ethernet MAC address**.

**Tabel decimal, binary, dan hexadecimal (0000 sampai 1111)**

Gambar tabel ini ada di materi, tetapi isinya tidak terbaca di OCR. Tabel di bawah saya tulis ulang (**Tambahan**).

| Decimal | Binary | Hex |     | Decimal | Binary | Hex   |
| ------- | ------ | --- | --- | ------- | ------ | ----- |
| 0       | 0000   | 0   |     | 8       | 1000   | 8     |
| 1       | 0001   | 1   |     | 9       | 1001   | 9     |
| 2       | 0010   | 2   |     | 10      | 1010   | **A** |
| 3       | 0011   | 3   |     | 11      | 1011   | **B** |
| 4       | 0100   | 4   |     | 12      | 1100   | **C** |
| 5       | 0101   | 5   |     | 13      | 1101   | **D** |
| 6       | 0110   | 6   |     | 14      | 1110   | **E** |
| 7       | 0111   | 7   |     | 15      | 1111   | **F** |

**Format IPv6 address**

- Panjang IPv6 = **128 bit**. Setiap 4 bit diwakili satu digit hex, jadi totalnya **32 digit hexadecimal**.
- IPv6 **tidak case-sensitive**, boleh ditulis huruf kecil atau besar.
- **Preferred format**: `x:x:x:x:x:x:x:x`. Ada **8 bagian**, masing-masing berisi **4 digit hex**.
- Pada IPv4, 8 bit disebut **octet**. Pada IPv6, **hextet** adalah istilah **tidak resmi** untuk segmen **16 bit** atau empat digit hex.
- Setiap hextet bernilai dari `0000` sampai `FFFF` (16 binary digits, dari `0000 0000 0000 0000` sampai `1111 1111 1111 1111`).

|               | IPv4           | IPv6                         |
| ------------- | -------------- | ---------------------------- |
| Panjang       | 32 bit         | 128 bit                      |
| Notasi        | Dotted decimal | Hexadecimal                  |
| Pemisah       | Titik (.)      | Titik dua (:)                |
| Nama segmen   | Octet (8 bit)  | Hextet (16 bit, tidak resmi) |
| Jumlah segmen | 4              | 8                            |

Topologi contoh IPv6 pada gambar memakai tiga jaringan: `2001:db8:acad:1::/64`, `2001:db8:acad:2::/64`, dan `2001:db8:acad:3::/64`, dengan interface router G0/0 dan S0/0/0.

### 5.2.3 Decimal to Hexadecimal Conversions

Langkahnya:

1. Ubah angka decimal menjadi **8-bit binary**.
2. Bagi binary menjadi **kelompok 4 bit**, mulai dari paling kanan.
3. Ubah setiap kelompok 4 bit menjadi satu digit hex.

Contoh **168**:

1. 168 = `10101000`.
2. Dibagi dua: `1010` dan `1000`.
3. `1010` = A, `1000` = 8.

Jawaban: **168 = A8** dalam hexadecimal.

### 5.2.4 Hexadecimal to Decimal Conversion

Langkahnya:

1. Ubah setiap digit hex menjadi **4-bit binary**.
2. Gabungkan menjadi **kelompok 8 bit**, mulai dari paling kanan.
3. Ubah setiap kelompok 8 bit menjadi decimal.

Contoh **D2**:

1. D = `1101`, 2 = `0010`.
2. Digabung: `11010010`.
3. `11010010` = 128 + 64 + 16 + 2 = **210**.

Jawaban: **D2 = 210** dalam decimal.

**Tambahan: cara cepat tanpa binary.** Digit kiri dikali 16, lalu ditambah digit kanan. Contoh D2 = 13 x 16 + 2 = 208 + 2 = 210. Sebaliknya, 168 dibagi 16 = 10 sisa 8, jadi A8.

### Kuis 5.2 (Check Your Understanding)

| No  | Pertanyaan                                              | Jawaban | Cara cek              |
| --- | ------------------------------------------------------- | ------- | --------------------- |
| 1   | Which is the hexadecimal equivalent of 202?             | **CA**  | 202 = 1100 1010 = C A |
| 2   | Which is the hexadecimal equivalent of 254?             | **FE**  | 254 = 1111 1110 = F E |
| 3   | Which is the decimal equivalent of A9?                  | **169** | 10 x 16 + 9 = 169     |
| 4   | Which of the following is the decimal equivalent of 7D? | **125** | 7 x 16 + 13 = 125     |

Nilai yang terekam: **100%**.

---

## 5.3 Module Practice and Quiz

### 5.3.1 What did I learn in this module?

**Binary Number System**

- Binary terdiri dari angka 0 dan 1 (bits). Decimal terdiri dari 10 digit, 0 sampai 9.
- Host, server, dan network device memakai binary IPv4 address untuk saling mengenali.
- Kamu harus memahami binary addressing dan cara konversi antara binary dan dotted decimal.

**Hexadecimal Number System**

- Hexadecimal adalah sistem base 16 dengan angka 0 sampai 9 dan huruf A sampai F.
- Dipakai untuk IPv6 address dan Ethernet MAC address.
- IPv6 panjangnya 128 bit, setiap 4 bit = satu digit hex, total 32 digit hex.
- **Hex ke decimal**: ubah hex ke binary dulu, lalu binary ke decimal.
- **Decimal ke hex**: ubah decimal ke binary dulu, lalu binary ke hex.

### Kunci Jawaban Module Quiz

| No  | Pertanyaan                                                                                                                                   | Jawaban                                                                                                | Cara cek                                                         |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| 1   | What is the binary representation for the decimal number 173?                                                                                | **10101101**                                                                                           | 128 + 32 + 8 + 4 + 1 = 173                                       |
| 2   | Given the binary address of 11101100 00010001 00001100 00001010, which address does this represent in dotted decimal format?                 | **236.17.12.10**                                                                                       | 236, 17, 12, 10                                                  |
| 3   | How many binary bits exist within an IPv6 address?                                                                                           | **128**                                                                                                |                                                                  |
| 4   | What is the binary equivalent of the decimal number 232?                                                                                     | **11101000**                                                                                           | 128 + 64 + 32 + 8 = 232                                          |
| 5   | Which two statements are correct about IPv4 and IPv6 addresses? (Choose two.)                                                                | **IPv4 addresses are 32 bits in length** dan **IPv6 addresses are represented by hexadecimal numbers** |                                                                  |
| 6   | Which IPv4 address format was created for ease of use by people and is expressed as 201.192.1.14?                                            | **Dotted decimal**                                                                                     |                                                                  |
| 7   | What is the dotted decimal representation of the IPv4 address 11001011.00000000.01110001.11010011?                                           | **203.0.113.211**                                                                                      | 203, 0, 113, 211                                                 |
| 8   | What is the decimal equivalent of the binary number 10010101?                                                                                | **149**                                                                                                | 128 + 16 + 4 + 1 = 149                                           |
| 9   | What is the decimal equivalent of the hex number 0x3F?                                                                                       | **63**                                                                                                 | 3 x 16 + 15 = 63                                                 |
| 10  | What is the dotted decimal representation of the IPv4 address which is represented as the binary string 00001010.01100100.00010101.00000001? | **10.100.21.1**                                                                                        | 10, 100, 21, 1                                                   |
| 11  | What is the decimal equivalent of 0xC9?                                                                                                      | **201**                                                                                                | 12 x 16 + 9 = 201                                                |
| 12  | Which is a valid hexadecimal number?                                                                                                         | **f**                                                                                                  | Hex hanya memakai 0 sampai 9 dan A sampai F. G dan J tidak valid |
| 13  | What is the binary representation of 0xCA?                                                                                                   | **11001010**                                                                                           | C = 1100, A = 1010                                               |
| 14  | How many bits are in an IPv4 address?                                                                                                        | **32**                                                                                                 |                                                                  |

Nilai yang terekam: **93%** (13 dari 14 benar, lulus). OCR tidak merekam soal mana yang salah.

Catatan untuk soal 12: teks opsinya rusak di OCR (terbaca "ou", "G", "J", "Fr"). Jawaban **f** saya simpulkan dari aturan hexadecimal.

**Catatan prefix `0x`:** `0x3F`, `0xC9`, dan `0xCA` adalah cara menulis angka hexadecimal. `0x` hanya penanda, bukan bagian nilainya.

---

## Poin Kunci untuk Ujian

1. IPv4 = **32 bit** = 4 octet x 8 bit, ditulis **dotted decimal**. IPv6 = **128 bit** = 8 hextet x 16 bit, ditulis **hexadecimal**.
2. Deret positional value binary: **128, 64, 32, 16, 8, 4, 2, 1**. Satu octet maksimal 255 (`11111111`).
3. **Binary ke decimal**: jumlahkan positional value di posisi yang bernilai 1.
4. **Decimal ke binary**: dari kiri ke kanan, kalau n >= positional value tulis 1 lalu kurangi, kalau tidak tulis 0.
5. **Satu digit hex = 4 bit**. A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.
6. **Decimal ke hex**: decimal, lalu 8-bit binary, lalu dua kelompok 4 bit, lalu dua digit hex. **Hex ke decimal**: kebalikannya.
7. Hexadecimal dipakai untuk **IPv6 address** dan **Ethernet MAC address**.
8. IPv6 **tidak case-sensitive**. Preferred format `x:x:x:x:x:x:x:x`. **Hextet** adalah istilah tidak resmi.
9. Konversi yang sering keluar: 192 = `11000000`, 168 = `10101000`, 172 = `10101100`, 10 = `00001010`, 255 = `11111111`.
10. Cek soal pilihan ganda per octet. Pengecoh biasanya hanya salah satu octet atau menukar urutan octet.
