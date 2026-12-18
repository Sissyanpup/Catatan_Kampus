# Rangkuman Modul 12: IPv6 Addressing (Cisco ITN)

Sumber: catatan OCR `modul120-125.md` dan `modul126-129.md` (diambil 17 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Implement an IPv6 addressing scheme.

| Topic | Topic Objective |
|---|---|
| 12.1 IPv4 Issues | Menjelaskan mengapa IPv6 dibutuhkan |
| 12.2 IPv6 Address Representation | Menjelaskan cara penulisan IPv6 address |
| 12.3 IPv6 Address Types | Membandingkan jenis-jenis IPv6 address |
| 12.4 GUA and LLA Static Configuration | Mengonfigurasi GUA dan LLA secara static |
| 12.5 Dynamic Addressing for IPv6 GUAs | Menjelaskan cara mengonfigurasi GUA secara dinamis |
| 12.6 Dynamic Addressing for IPv6 LLAs | Mengonfigurasi LLA secara dinamis |
| 12.7 IPv6 Multicast Addresses | Mengenali IPv6 multicast address |
| 12.8 Subnet an IPv6 Network | Menerapkan skema IPv6 address dengan subnet |

---

## 12.0 Introduction

Di banyak jaringan, IPv4 dan IPv6 bekerja berdampingan. Subnetting IPv6 ternyata **jauh lebih mudah** daripada subnetting IPv4, dan di akhir modul ada Packet Tracer untuk mempraktikkannya.

---

## 12.1 IPv4 Issues

### 12.1.1 Need for IPv6

Pendorong utama perpindahan ke IPv6 adalah **habisnya IPv4 address**.

| | IPv4 | IPv6 |
|---|---|---|
| Panjang alamat | 32 bit | **128 bit** |
| Jumlah alamat (teoretis) | 4,3 miliar | **340 undecillion** (340 diikuti 36 nol) |
| Protokol ICMP | ICMPv4 | **ICMPv6**, dengan address resolution dan address autoconfiguration |

Kelima RIR sudah kehabisan IPv4 address:

| RIR | IPv4 exhaustion date |
|---|---|
| APNIC | April 2011 |
| RIPE NCC | September 2012 |
| LACNIC | Juni 2014 |
| ARIN | Juli 2015 |
| AfriNIC | 2020 |

- **Private address + NAT** memperlambat habisnya IPv4. Namun, NAT bermasalah untuk banyak aplikasi, menambah latency, dan menghambat komunikasi **peer-to-peer**.
- Dua penyedia seluler terbesar di Amerika Serikat melaporkan lebih dari 90% trafiknya memakai IPv6.
- YouTube, Facebook, dan Netflix sudah beralih. Microsoft, Facebook, dan LinkedIn menuju IPv6-only di jaringan internal.
- Tahun 2018, Comcast melaporkan deployment lebih dari 65% dan British Sky Broadcasting lebih dari 86%.
- **Internet of Things (IoT)** menambah jumlah perangkat yang butuh alamat: mobil, perangkat biomedis, peralatan rumah tangga, sampai ekosistem alam.

### 12.1.2 IPv4 and IPv6 Coexistence

Tidak ada tanggal pasti untuk pindah ke IPv6. Keduanya akan berdampingan selama bertahun-tahun. IETF menyediakan tiga kelompok teknik migrasi:

| Teknik | Cara kerja |
|---|---|
| **Dual stack** | Perangkat menjalankan protocol stack IPv4 dan IPv6 **bersamaan** di network segment yang sama. Disebut juga **native IPv6** |
| **Tunneling** | Paket IPv6 **dibungkus di dalam paket IPv4** supaya bisa melewati jaringan IPv4 |
| **Translation** | **NAT64** menerjemahkan paket IPv6 menjadi IPv4 dan sebaliknya, mirip NAT di IPv4 |

> Tunneling dan translation hanya untuk masa transisi dan dipakai jika perlu. Tujuan akhirnya adalah komunikasi **native IPv6** dari source sampai destination.

### 12.1.3 Check Your Understanding: IPv4 Issues

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is the most important motivating factor for moving to IPv6? | **Depletion of IPv4 addresses** | |
| 2 | True or False: 4 out of 5 RIRs no longer have enough IPv4 addresses to allocate to customers on a regular basis. | **False** (perlu dicek) | Materi 12.1.1 menyebut **kelima** RIR sudah kehabisan |
| 3 | Which of the following techniques use native IPv6 connectivity? | **Dual stack** | Tunneling dan translation hanya teknik transisi |

Nilai kuis ini tidak terekam. Jawaban soal 2 saya ambil dari materi. Soalnya mungkin ditulis sebelum AfriNIC kehabisan alamat, jadi cocokkan dengan hasil di NetAcad.

---

## 12.2 IPv6 Address Representation

### 12.2.1 IPv6 Addressing Formats

- Panjang **128 bit**, ditulis dengan **32 digit heksadesimal**. Satu digit mewakili 4 bit.
- Huruf besar dan huruf kecil **sama saja** (*not case-sensitive*).
- **Hextet** adalah istilah tidak resmi untuk satu segmen **16 bit** = 4 digit heksadesimal. Satu alamat berisi **8 hextet**.
- **Preferred format**: `x:x:x:x:x:x:x:x`, semua 32 digit ditulis lengkap. Format ini belum tentu yang paling praktis.

```
   x  :  x  :  x  :  x  :  x  :  x  :  x  :  x
 0000  0000  0000  0000  0000  0000  0000  0000
  sampai
 ffff  ffff  ffff  ffff  ffff  ffff  ffff  ffff
```

Contoh preferred format (angka nolnya banyak yang rusak di OCR, jadi saya pulihkan):

```
2001:0db8:0000:1111:0000:0000:0000:0200
2001:0db8:0000:00a3:abcd:0000:0000:1234
2001:0db8:000a:0001:c012:9aff:fe9a:19ac
fe80:0000:0000:0000:0123:4567:89ab:cdef
0000:0000:0000:0000:0000:0000:0000:0001
```

### 12.2.2 Rule 1: Omit Leading Zeros

Hapus **nol di depan** setiap hextet.

| Hextet | Menjadi |
|---|---|
| 01ab | 1ab |
| 09f0 | 9f0 |
| 0a00 | a00 |
| 00ab | ab |

Aturan ini **hanya untuk nol di depan**, tidak untuk nol di belakang. Kalau keduanya boleh dihapus, `abc` bisa berarti `0abc` atau `abc0`.

| Format | Alamat |
|---|---|
| Preferred | `2001:0db8:0000:00a3:ab00:0ab0:00ab:1234` |
| No leading 0s | `2001:db8:0:a3:ab00:ab0:ab:1234` |
| Preferred | `2001:0db8:000a:0001:c012:90ff:fe90:0001` |
| No leading 0s | `2001:db8:a:1:c012:90ff:fe90:1` |
| Preferred | `fe80:0000:0000:0000:0123:4567:89ab:cdef` |
| No leading 0s | `fe80:0:0:0:123:4567:89ab:cdef` |

### 12.2.3 Rule 2: Double Colon

**Double colon (`::`)** menggantikan **satu deret berurutan** berisi satu atau lebih hextet yang semuanya nol.

```
2001:db8:cafe:1:0:0:0:1   menjadi   2001:db8:cafe:1::1
```

- `::` **hanya boleh dipakai satu kali** dalam satu alamat.
- Jika ada lebih dari satu deret nol, pakai `::` di deret **terpanjang**. Jika sama panjang, pakai di deret **pertama**.
- Gabungan Rule 1 dan Rule 2 menghasilkan **compressed format**.

Contoh yang **salah**: `2001:db8::abcd::1234`. Alamat ini ambigu karena bisa berarti:

- `2001:db8::abcd:0000:0000:1234`
- `2001:db8::abcd:0000:0000:0000:1234`
- `2001:db8:0000:abcd::1234`
- `2001:db8:0000:0000:abcd::1234`

**Tambahan: contoh kompresi lengkap.** Tabel contoh di 12.2.3 tidak terbaca, jadi saya buat sendiri dari alamat di 12.2.1.

| Preferred | No leading 0s | Compressed |
|---|---|---|
| `2001:0db8:0000:1111:0000:0000:0000:0200` | `2001:db8:0:1111:0:0:0:200` | `2001:db8:0:1111::200` |
| `2001:0db8:0000:00a3:abcd:0000:0000:1234` | `2001:db8:0:a3:abcd:0:0:1234` | `2001:db8:0:a3:abcd::1234` |
| `fe80:0000:0000:0000:0123:4567:89ab:cdef` | `fe80:0:0:0:123:4567:89ab:cdef` | `fe80::123:4567:89ab:cdef` |
| `0000:0000:0000:0000:0000:0000:0000:0001` | `0:0:0:0:0:0:0:1` | `::1` |
| `0000:0000:0000:0000:0000:0000:0000:0000` | `0:0:0:0:0:0:0:0` | `::` |

### 12.2.4 Check Your Understanding: IPv6 Address Representation

| Preferred format | Omit leading zeroes | Compressed |
|---|---|---|
| `2001:0db8:ef01:2345:0678:0910:aaaa:bbbb` | `2001:db8:ef01:2345:678:910:aaaa:bbbb` | Sama, karena tidak ada hextet nol |
| `2001:0db8:2233:4455:6677:0000:0000:0101` | `2001:db8:2233:4455:6677:0:0:101` | `2001:db8:2233:4455:6677::101` |

Hanya dua alamat yang terekam. Jawaban baris kedua saya hitung sendiri.

---

## 12.3 IPv6 Address Types

### 12.3.1 Unicast, Multicast, Anycast

| Jenis | Fungsi |
|---|---|
| **Unicast** | Mengenali **satu interface** secara unik |
| **Multicast** | Mengirim satu paket ke **banyak tujuan** |
| **Anycast** | Unicast address yang dipasang di **beberapa perangkat**. Paket dikirim ke perangkat **terdekat**. Di luar cakupan kursus ini |

> **IPv6 tidak punya broadcast address.** Penggantinya **all-nodes multicast address**, yang efeknya sama.

### 12.3.2 IPv6 Prefix Length

- IPv6 hanya memakai **prefix length** (slash notation), **tidak memakai subnet mask** dotted-decimal.
- Rentangnya **0 sampai 128**. Untuk LAN dan kebanyakan jaringan disarankan **/64**.

```
        64 bit (Prefix)      |      64 bit (Interface ID)
 2001:0db8:000a:0000         :  0000:0000:0000:0000        = 2001:db8:a::/64
```

Interface ID 64 bit disarankan karena **SLAAC** membutuhkannya. Subnetting juga jadi lebih mudah dibuat dan dikelola.

### 12.3.3 Types of IPv6 Unicast Addresses

**Source IPv6 address selalu unicast.** Destination boleh unicast atau multicast.

| Jenis unicast | Rentang |
|---|---|
| **Global Unicast (GUA)** | 2000::/3 |
| **Link-local (LLA)** | fe80::/10 |
| **Loopback** | ::1/128 |
| **Unspecified address** | :: |
| **Unique local** | fc00::/7 (fc00 sampai fdff) |
| **Embedded IPv4** | |

Gambarnya hanya terbaca sebagian. Loopback dan Unspecified saya lengkapi sendiri rentangnya.

Satu interface IPv6 biasanya punya **dua unicast address**:

| | GUA | LLA |
|---|---|---|
| Mirip dengan | Public IPv4 address | |
| Jangkauan | Unik **global** dan bisa dirutekan di internet | Hanya di **satu link** (subnet) |
| Wajib? | Tidak | **Ya**, di setiap interface IPv6 |
| Router meneruskan? | Ya | **Tidak** |
| Cara pemberian | Static atau dinamis | Static atau dinamis |

### 12.3.4 A Note About the Unique Local Address

**Unique local address (ULA)**, fc00::/7, belum umum dipakai. Alamat ini mirip private address RFC 1918, tetapi ada perbedaan:

- dipakai untuk alamat lokal di dalam satu site atau antara beberapa site;
- cocok untuk perangkat yang tidak pernah perlu mengakses jaringan lain, misalnya server internal dan printer;
- **tidak dirutekan secara global dan tidak diterjemahkan** ke global IPv6 address.

Banyak site memakai private address untuk menyembunyikan jaringan dari ancaman. Itu bukan tujuan teknologi ini. IETF tetap menyarankan pengamanan di router yang menghadap internet.

### 12.3.5 IPv6 GUA

- Unik secara global dan bisa dirutekan di internet IPv6, setara dengan public IPv4 address.
- **ICANN** (operator IANA) membagikan blok alamat ke lima RIR.
- Saat ini yang dibagikan hanya GUA dengan **tiga bit pertama 001**, yaitu **2000::/3**. Digit pertamanya **2 atau 3**.
- Rentang hextet pertama: `2000` (0010 0000 0000 0000) sampai `3fff` (0011 1111 1111 1111). Ini 1/8 dari seluruh ruang alamat IPv6.
- **2001:db8::/32** dicadangkan untuk **dokumentasi** dan contoh.

### 12.3.6 IPv6 GUA Structure

```
|        48 bit          |  16 bit   |     64 bit     |
| Global Routing Prefix  | Subnet ID |  Interface ID  |
|<------------- 64 bit (/64) ------->|

 2001 : db8 : acad        :  0001     :  0:0:0:10
```

| Bagian | Keterangan |
|---|---|
| **Global Routing Prefix** | Diberikan **ISP** ke pelanggan. Umumnya **/48** (3 hextet pertama). Ukurannya menentukan ukuran Subnet ID |
| **Subnet ID** | Dipakai organisasi untuk menandai subnet. **Tidak perlu meminjam bit** dari host portion |
| **Interface ID** | Setara host portion di IPv4. Dinamai begitu karena satu host bisa punya beberapa interface, dan tiap interface bisa punya beberapa IPv6 address |

Dengan /48 dan /64, **hextet keempat adalah Subnet ID**, dan empat hextet terakhir adalah Interface ID.

| Global Routing Prefix | Subnet ID (dengan /64) | Jumlah subnet |
|---|---|---|
| /48 | 16 bit | 65.536 |
| /32 | 32 bit | 4,3 miliar |

Setiap subnet /64 menampung **18 quintillion** perangkat.

Beda dengan IPv4:

- Alamat host **semua 1** boleh dipakai karena IPv6 tidak punya broadcast.
- Alamat host **semua 0** juga boleh, tetapi dicadangkan sebagai **Subnet-Router anycast address** dan sebaiknya hanya untuk router.

### 12.3.7 IPv6 LLA

- LLA dipakai untuk berkomunikasi dengan perangkat di **link yang sama saja**.
- Setiap interface IPv6 **wajib** punya LLA. GUA tidak wajib.
- Jika tidak dikonfigurasi manual, perangkat **membuat LLA sendiri** tanpa DHCP server.
- Rentang **fe80::/10**: hextet pertama `fe80` sampai `febf`.

Kegunaan LLA:

1. Router memakai LLA router tetangga untuk mengirim **routing update**.
2. Host memakai LLA router lokal sebagai **default gateway**. Yang biasa dipakai memang LLA router, bukan GUA-nya.

| Cara mendapat LLA | Keterangan |
|---|---|
| **Statically** | Dikonfigurasi manual |
| **Dynamically** | Interface ID dibuat dari nilai acak atau metode **EUI** (memakai MAC address) |

### 12.3.8 Check Your Understanding: IPv6 Address Types

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is the recommended prefix length for most IPv6 subnets? | **/64** | |
| 2 | Which part of a GUA is assigned by the ISP? | **Global routing prefix** | Subnet ID diatur organisasi sendiri |
| 3 | Which type of IPv6 unicast address is not routable between networks? | **LLA** | |
| 4 | True or false? The Subnet ID field in a GUA must borrow bits from the interface ID. | **False** | Subnet ID sudah punya field sendiri |
| 5 | What type of IPv6 address begins with fe80? | **LLA** | |

Nilai yang terekam: **100%**.

---

## 12.4 GUA and LLA Static Configuration

### 12.4.1 Static GUA Configuration on a Router

Perintah IPv6 di Cisco IOS mirip perintah IPv4. Biasanya cukup mengganti `ip` dengan `ipv6`.

| Protokol | Perintah |
|---|---|
| IPv4 | `ip address ip-address subnet-mask` |
| IPv6 | `ipv6 address ipv6-address/prefix-length` |

Tidak ada spasi antara alamat dan prefix length.

| Interface R1 | Subnet | GUA | LLA (12.4.3) |
|---|---|---|---|
| G0/0/0 | 2001:db8:acad:1::/64 | 2001:db8:acad:1::1/64 | fe80::1:1 |
| G0/0/1 | 2001:db8:acad:2::/64 | 2001:db8:acad:2::1/64 | fe80::2:1 |
| S0/1/0 | 2001:db8:acad:3::/64 | 2001:db8:acad:3::1/64 | fe80::3:1 |

```
R1(config)# interface gigabitethernet 0/0/0
R1(config-if)# ipv6 address 2001:db8:acad:1::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitethernet 0/0/1
R1(config-if)# ipv6 address 2001:db8:acad:2::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface serial 0/1/0
R1(config-if)# ipv6 address 2001:db8:acad:3::1/64
R1(config-if)# no shutdown
```

### 12.4.2 Static GUA Configuration on a Windows Host

Contoh pengaturan PC1 di *Internet Protocol Version 6 (TCP/IPv6) Properties*:

| Pengaturan | Nilai |
|---|---|
| IPv6 address | 2001:db8:acad:1::10 |
| Subnet prefix length | 64 |
| Default gateway | 2001:db8:acad:1::1 |

Default gateway boleh diisi GUA atau LLA router. **Best practice: pakai LLA router.**

Konfigurasi static di client tidak cocok untuk jaringan besar. Dua cara mendapat GUA otomatis:

- **SLAAC** (Stateless Address Autoconfiguration)
- **Stateful DHCPv6**

Jika memakai DHCPv6 atau SLAAC, LLA router otomatis menjadi default gateway.

### 12.4.3 Static Configuration of a Link-Local Unicast Address

LLA manual mudah dikenali dan diingat. Biasanya cukup dilakukan di **router**, karena LLA router dipakai sebagai default gateway dan di router advertisement.

Perintah: `ipv6 address ipv6-link-local-address link-local`. Parameter **`link-local` wajib** untuk alamat dengan hextet pertama `fe80` sampai `febf`.

```
R1(config)# interface gigabitethernet 0/0/0
R1(config-if)# ipv6 address fe80::1:1 link-local
R1(config-if)# exit
R1(config)# interface gigabitethernet 0/0/1
R1(config-if)# ipv6 address fe80::2:1 link-local
R1(config-if)# exit
R1(config)# interface serial 0/1/0
R1(config-if)# ipv6 address fe80::3:1 link-local
R1(config-if)# exit
```

LLA yang sama boleh dipakai di setiap link, asalkan unik di link itu. Praktik yang umum adalah memberi LLA berbeda per interface supaya router dan interface-nya mudah dikenali.

### 12.4.4 Syntax Checker: GUA and LLA Static Configuration

Urutan untuk setiap interface: LLA, GUA, aktifkan, keluar.

```
R1(config)# interface g0/0/0
R1(config-if)# ipv6 address fe80::1:1 link-local
R1(config-if)# ipv6 address 2001:db8:acad:1::1/64
R1(config-if)# no shutdown
%LINK-3-UPDOWN: Interface GigabitEthernet0/0/0, changed state to up
R1(config-if)# exit
R1(config)# interface g0/0/1
R1(config-if)# ipv6 address fe80::2:1 link-local
R1(config-if)# ipv6 address 2001:db8:acad:2::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface s0/1/0
R1(config-if)# ipv6 address fe80::3:1 link-local
R1(config-if)# ipv6 address 2001:db8:acad:3::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
```

### 12.4.5 Packet Tracer: Basic Device Configuration

Kamu mengonfigurasi router yang menghubungkan dua LAN.

- Complete the network documentation.
- Perform basic device configurations on a router and a switch.
- Verify connectivity and troubleshoot any issues.

Topologinya salah satu dari tiga kemungkinan. Tabel alamatnya tidak terbaca di OCR.

---

## 12.5 Dynamic Addressing for IPv6 GUAs

### 12.5.1 RS and RA Messages

GUA dinamis diperoleh lewat pesan **ICMPv6**.

| Pesan | Pengirim | Penerima | Isi |
|---|---|---|---|
| **Router Solicitation (RS)** | Host | Semua **router** IPv6 | Meminta RA |
| **Router Advertisement (RA)** | Router | Semua **node** IPv6 | Informasi alamat |

RA dikirim **setiap 200 detik** dan juga sebagai balasan RS.

> Router harus diaktifkan sebagai router IPv6 dengan perintah global configuration **`ipv6 unicast-routing`**. Fitur ini **tidak aktif secara default**.

Isi pesan RA:

- **Network prefix dan prefix length**: jaringan tempat perangkat berada.
- **Default gateway address**: berupa **LLA**, yaitu source IPv6 address dari pesan RA.
- **DNS addresses dan domain name**.

RA hanya berupa **saran**. Keputusan akhir ada di sistem operasi perangkat.

| | Method 1: SLAAC | Method 2: SLAAC + stateless DHCPv6 | Method 3: Stateful DHCPv6 |
|---|---|---|---|
| GUA dari | Dibuat sendiri (prefix dari RA) | Dibuat sendiri (prefix dari RA) | **DHCPv6 server** |
| Default gateway dari | RA | RA | **RA** |
| DNS dan domain name dari | RA | **Stateless DHCPv6 server** | **Stateful DHCPv6 server** |
| Butuh DHCPv6 server? | Tidak | Ya | Ya |

### 12.5.2 Method 1: SLAAC

**SLAAC** membuat perangkat bisa menyusun GUA sendiri tanpa DHCPv6. Sifatnya **stateless**: tidak ada server pusat yang membagikan GUA atau mencatat siapa memakai alamat apa.

1. Router mengirim RA berisi prefix untuk link lokal.
2. PC mengambil prefix dari RA, lalu membuat Interface ID sendiri.

| Bagian GUA | Asal |
|---|---|
| **Prefix** | Dari pesan RA |
| **Interface ID** | Proses **EUI-64** atau **angka acak 64 bit**, tergantung sistem operasi |

### 12.5.3 Method 2: SLAAC and Stateless DHCPv6

1. PC mengirim RS ke semua router: "I need addressing information."
2. Router mengirim RA dengan Method 2: prefix, prefix length, dan default gateway tersedia, tetapi DNS harus diminta ke DHCPv6 server.
3. PC mengirim **DHCPv6 Solicit** ke semua DHCPv6 server untuk meminta informasi lainnya.

**Stateless DHCPv6 server** hanya membagikan alamat DNS dan domain name. Ia **tidak membagikan GUA**.

### 12.5.4 Method 3: Stateful DHCPv6

1. PC mengirim RS ke semua router.
2. Router mengirim RA dengan Method 3: "I am your default gateway, but you need to ask a stateful DHCPv6 server for your IPv6 address and other addressing information."
3. PC mengirim DHCPv6 Solicit untuk meminta GUA dan informasi lainnya.

Stateful DHCPv6 mirip DHCP di IPv4. Server membagikan alamat dan **mencatat** perangkat mana memakai alamat mana.

> **Default gateway dinamis hanya bisa didapat dari RA.** DHCPv6 server, baik stateless maupun stateful, tidak memberikan default gateway.

### 12.5.5 EUI-64 Process vs. Randomly Generated

Pada Method 1 dan Method 2, client sudah tahu prefix dari RA, tetapi harus membuat Interface ID sendiri dengan EUI-64 atau angka acak 64 bit.

### 12.5.6 EUI-64 Process

**EUI-64** mengubah MAC address 48 bit menjadi Interface ID 64 bit dengan menyisipkan 16 bit di tengahnya.

| Bagian MAC address | Panjang | Keterangan |
|---|---|---|
| **OUI** (Organizationally Unique Identifier) | 24 bit (6 digit hex) | Kode vendor dari IEEE |
| **Device Identifier** | 24 bit (6 digit hex) | Nilai unik di dalam OUI itu |

Contoh dengan MAC address `fc99:4775:cee0`:

| Langkah | Hasil |
|---|---|
| 1. Pisahkan OUI dan Device Identifier | `fc-99-47` dan `75-ce-e0` |
| 2. Sisipkan **`fffe`** di tengah | `fc-99-47-ff-fe-75-ce-e0` |
| 3. Balik **bit ke-7** (U/L bit) | `fc` = 1111 11**0**0 menjadi 1111 11**1**0 = `fe` |
| **Interface ID** | **`fe99:47ff:fe75:cee0`** |

U/L adalah singkatan dari *Universally/Locally*. Jika bit ke-7 bernilai 0 menjadi 1, dan sebaliknya.

**Ciri alamat EUI-64:** ada **`ff:fe`** di tengah Interface ID.

> **Catatan:** gambar 12.5.2 dan contoh `ipconfig` di 12.5.6 dan 12.6.2 menulis `fc99:47ff:fe75:cee0`, padahal hasil hitungan di atas `fe99:47ff:fe75:cee0`. Di contoh itu bit ke-7 tampaknya belum dibalik. Untuk ujian, ikuti langkah EUI-64: bit ke-7 harus dibalik.

```
IPv6 Address. . . . . . . . . . . : 2001:db8:acad:1:fc99:47ff:fe75:cee0
Link-local IPv6 Address . . . . . : fe80::fc99:47ff:fe75:cee0
Default Gateway . . . . . . . . . : fe80::1
```

| Kelebihan EUI-64 | Kekurangan EUI-64 |
|---|---|
| Administrator mudah melacak IPv6 address ke perangkat lewat MAC address | **Privasi**: paket bisa dilacak ke komputer fisiknya |

### 12.5.7 Randomly Generated Interface IDs

| Sistem operasi | Metode |
|---|---|
| Windows XP dan sebelumnya | EUI-64 |
| **Windows Vista dan sesudahnya** | **Acak** |

```
IPv6 Address. . . . . . . . . . . : 2001:db8:acad:1:50a5:8a35:a5bb:66e1
Link-local IPv6 Address . . . . . : fe80::50a5:8a35:a5bb:66e1
Default Gateway . . . . . . . . . : fe80::1
```

**Duplicate Address Detection (DAD)** memastikan alamat unicast unik. Cara kerjanya mirip ARP request untuk alamat sendiri: jika tidak ada balasan, berarti alamat itu unik.

### 12.5.8 Check Your Understanding: Dynamic Addressing for IPv6 GUAs

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | True or false? RA messages are sent to all IPv6 routers by hosts requesting addressing information. | **False** | Itu pesan **RS**. RA dikirim router ke semua node |
| 2 | Which dynamic addressing method for GUAs is the one where devices rely solely on the contents of the RA message for their addressing information? | **Method 1: SLAAC** | |
| 3 | Which dynamic addressing method for GUAs is the one where devices rely solely on a DHCPv6 server for their addressing information? | **Method 3: Stateful DHCPv6** | |
| 4 | Which dynamic addressing method for GUAs is the one where devices get their IPv6 configuration in a RA message and request DNS information from a DHCPv6 server? | **Method 2: SLAAC and stateless DHCPv6** | |
| 5 | What are the two methods a device can use to generate its own IPv6 interface ID? | **EUI-64** dan **Randomly generated** | |

Nilai yang terekam: **100%**.

---

## 12.6 Dynamic Addressing for IPv6 LLAs

### 12.6.1 Dynamic LLAs

LLA dinamis = prefix **fe80::/10** + Interface ID dari **EUI-64** atau **angka acak 64 bit**. Dengan cara apa pun alamat dibuat, konfigurasinya tetap harus diverifikasi.

### 12.6.2 Dynamic LLAs on Windows

Windows biasanya memakai **metode yang sama** untuk GUA dari SLAAC dan LLA dinamis. Karena itu Interface ID keduanya sama di contoh `ipconfig` 12.5.6 dan 12.5.7.

### 12.6.3 Dynamic LLAs on Cisco Routers

- Router Cisco **otomatis membuat LLA** saat GUA dipasang di interface.
- Cisco IOS memakai **EUI-64** secara default untuk semua LLA.
- **Serial interface** tidak punya MAC address, jadi router memakai MAC address dari Ethernet interface.
- Kekurangannya: Interface ID panjang dan sulit diingat. Karena itu LLA di router umumnya dikonfigurasi **static**.

```
R1# show interface gigabitEthernet 0/0/0
GigabitEthernet0/0/0 is up, line protocol is up
  Hardware is ISR4221-2x1GE, address is 7079.b392.3640 (bia 7079.b392.3640)

R1# show ipv6 interface brief
GigabitEthernet0/0/0   [up/up]
    FE80::7279:B3FF:FE92:3640
    2001:DB8:ACAD:1::1
GigabitEthernet0/0/1   [up/up]
    FE80::7279:B3FF:FE92:3641
    2001:DB8:ACAD:2::1
Serial0/1/0            [up/up]
    FE80::7279:B3FF:FE92:3640
    2001:DB8:ACAD:3::1
Serial0/1/1            [down/down]
    unassigned
```

MAC `7079.b392.3640` menjadi `7279:b3ff:fe92:3640`: `70` berubah menjadi `72` karena bit ke-7 dibalik.

### 12.6.4 Verify IPv6 Address Configuration

| Perintah | Fungsi |
|---|---|
| **`show ipv6 interface brief`** | Ringkasan status dan IPv6 address setiap interface |
| **`show ipv6 route`** | Isi **IPv6 routing table**. Hanya menampilkan jaringan IPv6 |
| **`ping`** | Menguji konektivitas Layer 3 |

**`show ipv6 interface brief`**

- `[up/up]` adalah status Layer 1/Layer 2, sama dengan kolom Status dan Protocol di IPv4.
- Setiap interface punya dua alamat: yang pertama **LLA** (fe80), yang kedua **GUA**.
- LLA S0/1/0 sama dengan LLA G0/0/0 karena serial interface memakai MAC address Ethernet interface pertama yang tersedia. Ini boleh, karena LLA hanya harus unik di link-nya.

**`show ipv6 route`**

```
R1# show ipv6 route
IPv6 Routing Table - default - 7 entries
Codes: C - Connected, L - Local, S - Static, U - Per-user Static route
C   2001:DB8:ACAD:1::/64 [0/0]
     via GigabitEthernet0/0/0, directly connected
L   2001:DB8:ACAD:1::1/128 [0/0]
     via GigabitEthernet0/0/0, receive
C   2001:DB8:ACAD:2::/64 [0/0]
     via GigabitEthernet0/0/1, directly connected
L   2001:DB8:ACAD:2::1/128 [0/0]
     via GigabitEthernet0/0/1, receive
C   2001:DB8:ACAD:3::/64 [0/0]
     via Serial0/1/0, directly connected
L   2001:DB8:ACAD:3::1/128 [0/0]
     via Serial0/1/0, receive
L   FF00::/8 [0/0]
     via Null0, receive
```

| Kode | Arti | Prefix |
|---|---|---|
| **C** | Jaringan yang terhubung langsung. Muncul jika interface punya GUA dan statusnya up/up | /64 |
| **L** | **Local route**: alamat GUA milik interface itu sendiri | **/128** |

**LLA tidak muncul di routing table** karena tidak bisa dirutekan.

**`ping`**

```
R1# ping 2001:db8:acad:1::10
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 2001:DB8:ACAD:1::10, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/1/1 ms
```

Saat melakukan ping ke **LLA** dari router, Cisco IOS meminta **exit interface**. LLA tujuan bisa ada di lebih dari satu link, jadi router perlu tahu harus lewat mana.

### 12.6.5 Syntax Checker: Verify IPv6 Address Configuration

Urutan perintah di R1:

1. `show ipv6 interface brief`
2. `show ipv6 route`
3. `ping 2001:db8:acad:1::10`

### 12.6.6 Packet Tracer: Configure IPv6 Addressing

Latihan mengonfigurasi IPv6 address di router, server, dan client, lalu memverifikasinya. Instruksi rincinya tidak terekam.

---

## 12.7 IPv6 Multicast Addresses

### 12.7.1 Assigned IPv6 Multicast Addresses

Prefix IPv6 multicast adalah **ff00::/8**. Multicast address **hanya bisa menjadi destination**, tidak pernah menjadi source.

Ada dua jenis: **well-known multicast address** dan **solicited-node multicast address**.

### 12.7.2 Well-Known IPv6 Multicast Addresses

Alamat ini dicadangkan untuk kelompok perangkat yang menjalankan protokol atau layanan yang sama, misalnya DHCPv6.

| Alamat | Grup | Anggota | Dipakai untuk |
|---|---|---|---|
| **ff02::1** | **All-nodes** | Semua perangkat IPv6 | Router mengirim **RA**. Efeknya sama dengan broadcast IPv4 |
| **ff02::2** | **All-routers** | Semua router IPv6 | Host mengirim **RS** |

Router masuk ke grup ff02::2 setelah diberi perintah `ipv6 unicast-routing`.

### 12.7.3 Solicited-Node IPv6 Multicast Addresses

Solicited-node multicast address mirip all-nodes, tetapi **dipetakan ke Ethernet multicast address khusus**. NIC bisa menyaring frame dari **destination MAC address** saja, tanpa meneruskannya ke proses IPv6. Perangkat yang bukan tujuan tidak perlu memproses paketnya.

**Tambahan:** alamatnya dibentuk dari prefix `ff02::1:ff00:0/104` ditambah 24 bit terakhir unicast address. Contoh: `2001:db8:acad:1::10` menjadi `ff02::1:ff00:10`.

### 12.7.4 Lab: Identify IPv6 Addresses

- Part 1: Identify the Different Types of IPv6 Addresses.
- Part 2: Examine a Host IPv6 Network Interface and Address.
- Part 3: Practice IPv6 Address Abbreviation.

Isi labnya tidak terekam.

---

## 12.8 Subnet an IPv6 Network

### 12.8.1 Subnet Using the Subnet ID

| | IPv4 | IPv6 |
|---|---|---|
| Cara membuat subnet | **Meminjam bit** dari host portion | Memakai field **Subnet ID** yang sudah tersedia |
| Subnetting dalam desain awal | Tidak, ditambahkan belakangan | **Ya** |
| Menghemat alamat | Perlu | **Tidak perlu** |
| Konversi biner | Perlu | **Tidak perlu**, cukup berhitung naik dalam heksadesimal |

Dengan Global Routing Prefix /48 dan Interface ID 64 bit:

- **Subnet ID 16 bit**: sampai **65.536 subnet**.
- **Interface ID 64 bit**: sampai **18 quintillion** host per subnet.

Subnetting ke dalam Interface ID bisa dilakukan, tetapi jarang diperlukan.

### 12.8.2 IPv6 Subnetting Example

Organisasi mendapat **2001:db8:acad::/48**. Global Routing Prefix tetap, hanya hextet Subnet ID yang naik dalam **heksadesimal**.

```
2001:db8:acad:0000::/64
2001:db8:acad:0001::/64
2001:db8:acad:0002::/64
...
2001:db8:acad:0009::/64
2001:db8:acad:000a::/64      <- setelah 9 adalah a, bukan 10
2001:db8:acad:000b::/64
2001:db8:acad:000c::/64
...
2001:db8:acad:ffff::/64
```

### 12.8.3 IPv6 Subnet Allocation

Topologi contoh butuh **5 subnet**: empat LAN dan satu serial link R1-R2. Serial link juga memakai **/64**, sama dengan LAN, karena IPv6 tidak perlu menghemat alamat.

| Subnet | Dipakai untuk |
|---|---|
| 2001:db8:acad:1::/64 | LAN R1 G0/0/0 (PC1) |
| 2001:db8:acad:2::/64 | LAN R1 G0/0/1 (PC2) |
| 2001:db8:acad:3::/64 | Serial link R1-R2 (S0/1/0) |
| 2001:db8:acad:4::/64 | LAN R2 G0/0/0 (PC3) |
| 2001:db8:acad:5::/64 | LAN R2 G0/0/1 (PC4) |

### 12.8.4 Router Configured with IPv6 Subnets

Setiap interface router berada di subnet IPv6 yang berbeda. Konfigurasi R1 sama persis dengan contoh di 12.4.1.

### 12.8.5 Check Your Understanding: Subnet an IPv6 Network

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | True or False? IPv6 was designed with subnetting in mind. | **True** | |
| 2 | Which field in an IPv6 GUA is used for subnetting? | **Subnet ID** | |
| 3 | Given a /48 Global Routing Prefix and a /64 prefix, what is the subnet portion of the following address: 2001:db8:cafe:1111:2222:3333:4444:5555 | **1111** | Hextet keempat |
| 4 | Given a /32 Global Routing Prefix and a /64 prefix, how many bits would be allocated for the Subnet ID? | **32** | 64 - 32 |

Nilai yang terekam: **100%**.

---

## 12.9 Module Practice and Quiz

### 12.9.1 Packet Tracer: Implement a Subnetted IPv6 Addressing Scheme

- Step 1: Determine IPv6 subnets and addressing scheme.
- Step 2: Configure IPv6 addressing on routers and PCs.
- Step 3: Verify IPv6 connectivity.

Jaringan untuk demo staf penjualan memakai subnet IPv6 berurutan untuk empat LAN. Subnet awalnya **2001:db8:acad:00c8::/64**, lalu naik satu per satu untuk empat subnet berikutnya. R1 G0/0 memakai `2001:db8:acad:00c8::1/64` dengan LLA `fe80::1`.

**Tambahan: lima subnet hasil hitungan saya**

| No | Subnet |
|---|---|
| 1 | 2001:db8:acad:00c8::/64 |
| 2 | 2001:db8:acad:00c9::/64 |
| 3 | 2001:db8:acad:00ca::/64 |
| 4 | 2001:db8:acad:00cb::/64 |
| 5 | 2001:db8:acad:00cc::/64 |

Pembagian subnet ke interface lain mengikuti tabel di file Packet Tracer, karena tabelnya tidak terbaca di OCR. Jangan lupa `ipv6 unicast-routing` di setiap router.

### 12.9.2 Lab: Configure IPv6 Addresses on Network Devices

- Part 1: Set Up Topology and Configure Basic Router and Switch Settings.
- Part 2: Configure IPv6 Addresses Manually.
- Part 3: Verify End-to-End Connectivity.

Tersedia dalam mode Packet Tracer Physical Mode (PTPM) dan peralatan lab. Verifikasinya memakai perintah `show`, `ping`, dan `traceroute`. Di topologi, port F0/6 S1 dan interface G0/0/1 R1 terlihat, tetapi tabel alamatnya tidak terbaca.

### 12.9.3 What did I learn in this module?

- **IPv4 issues:** IPv4 maksimal 4,3 miliar alamat. Private address dan NAT hanya memperlambat habisnya. Teknik migrasi: dual stack, tunneling, translation.
- **Penulisan alamat:** 128 bit, 32 digit heksadesimal, 8 hextet. Hapus nol di depan, lalu ganti satu deret hextet nol dengan `::`.
- **Jenis alamat:** unicast, multicast, anycast. Satu interface biasanya punya GUA dan LLA. GUA terdiri dari Global Routing Prefix, Subnet ID, dan Interface ID.
- **Konfigurasi static:** `ipv6 address ipv6-address/prefix-length` untuk GUA, ditambah parameter `link-local` untuk LLA.
- **GUA dinamis:** lewat RA dengan tiga metode, yaitu SLAAC, SLAAC + stateless DHCPv6, dan stateful DHCPv6.
- **LLA dinamis:** Cisco IOS memakai EUI-64. Verifikasi dengan `show ipv6 interface brief`, `show ipv6 route`, dan `ping`.
- **Multicast:** ff02::1 all-nodes, ff02::2 all-routers, dan solicited-node.
- **Subnetting:** memakai field Subnet ID. Prefix /48 menghasilkan 65.536 subnet /64.

> **Catatan:** ringkasan Cisco menulis bahwa pesan RA berisi prefix **dan interface ID**. Ini bertentangan dengan 12.5.2: RA hanya membawa prefix, sedangkan Interface ID dibuat client sendiri.

### Kunci Jawaban Module Quiz (12.9.4)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is the valid most compressed format possible of the IPv6 address 2001:0DB8:0000:AB00:0000:0000:0000:1234? | **2001:DB8:0:AB00::1234** | `::` untuk deret nol terpanjang. Nol di belakang AB00 tidak boleh dihapus |
| 2 | What is the prefix associated with the IPv6 address 2001:DB8:D15:EA:CC44::1/64? | **2001:DB8:D15:EA::/64** | Empat hextet pertama |
| 3 | What type of address is automatically assigned to an interface when IPv6 is enabled on that interface? | **Link-local** | |
| 4 | Which IPv6 network prefix is only intended for local links and can not be routed? | **FE80::/10** | |
| 5 | What is the purpose of the command ping ::1? | **It tests the internal configuration of an IPv6 host.** | ::1 adalah loopback |
| 6 | What is the interface ID of the IPv6 address 2001:DB8::1000:A9CD:47FF:FE57:FE94/64? | **A9CD:47FF:FE57:FE94** | Empat hextet terakhir. `::` di sini hanya mewakili satu hextet |
| 7 | What is the network address for the IPv6 address 2001:DB8:AA04:B5::1/64? | **2001:DB8:AA04:B5::/64** | Empat hextet pertama |
| 8 | Which address type is not supported in IPv6? | **Broadcast** | Diganti all-nodes multicast |
| 9 | What is indicated by a successful ping to the ::1 IPv6 address? | **IP is properly installed on the host.** | Loopback tidak menguji kabel atau gateway |
| 10 | What is the most compressed representation of the IPv6 address 2001:0db8:0000:abcd:0000:0000:0000:0001? | **2001:db8:0:abcd::1** | |
| 11 | What is the minimum configuration for a router interface that is enabled for IPv6? | **To have a link-local IPv6 address** | GUA tidak wajib |
| 12 | At a minimum, which address is required on IPv6-enabled interfaces? | **Link-local** | |
| 13 | What are three parts of an IPv6 global unicast address? (Choose three.) | **Global routing prefix** dari **ISP**; **Subnet ID** untuk jaringan di dalam site; **Interface ID** untuk mengenali **local host** | Lihat penjelasan di bawah |
| 14 | Your organization is issued the IPv6 prefix of 2001:db8:130f::/48 by your service provider. With this prefix, how many bits are available for your organization to create /64 subnetworks if interface ID bits are not borrowed? | **16** | 64 - 48 |
| 15 | Which type of IPv6 address is not routable and used only for communication on a single subnet? | **Link-local address** | Loopback hanya di dalam host itu sendiri |

Nilai yang terekam: **87%** (13 dari 15). **Lulus.**

**Soal 13 kemungkinan salah satu dari dua soal yang salah.** Tanda pilihan yang terekam ada di Subnet ID dan di "An interface ID that is used to identify the **local network** for a particular host". Pilihan kedua itu salah, karena Interface ID menandai **host**, bukan jaringan. Bedakan juga dua pilihan Global Routing Prefix: yang benar diberikan **ISP**, bukan *local administrator*.

Satu soal salah lainnya tidak bisa dipastikan dari OCR. Cek di **Review Assessment**.

---

## Poin Kunci untuk Ujian

1. IPv6 = **128 bit**, **32 digit heksadesimal**, **8 hextet** (16 bit per hextet).
2. Kompresi: hapus nol **di depan** hextet, lalu `::` **satu kali saja** di deret nol terpanjang.
3. IPv6 **tidak punya broadcast** dan tidak memakai subnet mask dotted-decimal.
4. Migrasi: **dual stack** (berjalan bersamaan), **tunneling** (IPv6 di dalam IPv4), **translation** (NAT64).
5. **GUA = 2000::/3** (diawali 2 atau 3), setara public IPv4 address.
6. **LLA = fe80::/10** (fe80 sampai febf). **Wajib** di setiap interface IPv6 dan **tidak dirutekan**.
7. **ULA = fc00::/7**. **Multicast = ff00::/8**. **Loopback = ::1**. **Dokumentasi = 2001:db8::/32**.
8. GUA = **Global Routing Prefix** (dari ISP) + **Subnet ID** + **Interface ID**. Ukuran umum: 48 + 16 + 64 bit.
9. Prefix yang disarankan adalah **/64**, karena SLAAC butuh Interface ID 64 bit.
10. Perintah GUA: `ipv6 address alamat/prefix`. Perintah LLA: `ipv6 address alamat link-local`.
11. Router baru mengirim RA setelah diberi **`ipv6 unicast-routing`**.
12. **RS**: host ke semua router (**ff02::2**). **RA**: router ke semua node (**ff02::1**), setiap **200 detik**.
13. **SLAAC**: semua dari RA. **Stateless DHCPv6**: GUA dibuat sendiri, DNS dari server. **Stateful DHCPv6**: GUA dan DNS dari server.
14. **Default gateway selalu dari RA**, berupa **LLA router**. DHCPv6 tidak memberikannya.
15. **EUI-64**: belah MAC address, sisipkan **fffe**, balik **bit ke-7**.
16. Windows Vista ke atas memakai Interface ID **acak**. Router Cisco memakai **EUI-64** untuk LLA.
17. **DAD** memastikan alamat unicast unik.
18. Routing table: **C** = jaringan terhubung langsung, **L** = alamat interface dengan **/128**. LLA tidak muncul.
19. Ping ke LLA dari router perlu **exit interface**.
20. Subnetting IPv6: naikkan **Subnet ID** dalam heksadesimal. /48 = **65.536 subnet** /64. Serial link juga memakai /64.
