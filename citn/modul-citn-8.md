# Rangkuman Modul 8: Network Layer (Cisco ITN)

Sumber: catatan OCR `modul80-82.md`, `modul83.md`, dan `modul84-86.md` (diambil 13 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Explain how routers use network layer protocols and services to enable end-to-end connectivity.

| Topic | Topic Objective |
|---|---|
| 8.1 Network Layer Characteristics | Menjelaskan cara network layer memakai protokol IP untuk komunikasi yang andal |
| 8.2 IPv4 Packet | Menjelaskan peran field utama di header IPv4 packet |
| 8.3 IPv6 Packet | Menjelaskan peran field utama di header IPv6 packet |
| 8.4 How a Host Routes | Menjelaskan cara perangkat jaringan memakai routing table untuk mengarahkan packet ke jaringan tujuan |
| 8.5 Router Routing Tables | Menjelaskan fungsi field di routing table router |

---

## 8.0 Introduction

Materi kursus ini bergerak dari bawah ke atas mengikuti layer OSI. Di network layer dibahas **communication protocol** dan **routing protocol**.

Contoh kasus: kamu mengirim email ke teman di kota atau negara lain. Temanmu tidak berada di jaringan yang sama denganmu, dan switched network biasa tidak bisa membawa pesan melewati batas jaringanmu sendiri. Untuk mengirim apa pun ke luar local network, kamu butuh **router**, dan untuk mengakses router kamu harus memakai **network layer protocol**. Modul ini juga berisi dua aktivitas Wireshark.

---

## 8.1 Network Layer Characteristics

### 8.1.1 The Network Layer

Network layer (**OSI Layer 3**) menyediakan layanan agar end device bisa bertukar data **antarjaringan**.

| Jenis protokol | Contoh |
|---|---|
| Network layer communication protocol utama | **IPv4** dan **IPv6** |
| Routing protocol | **OSPF** (*Open Shortest Path First*) |
| Messaging protocol | **ICMP** (*Internet Control Message Protocol*) |

Untuk komunikasi end-to-end melewati batas jaringan, network layer protocol menjalankan **empat operasi dasar**:

| Operasi | Penjelasan | Dilakukan oleh |
|---|---|---|
| **Addressing end devices** | End device harus dikonfigurasi dengan **IP address unik** sebagai identitas di jaringan | |
| **Encapsulation** | PDU dari transport layer dibungkus menjadi **packet**. Proses ini menambahkan **IP header** yang berisi IP address source dan destination | **Source** IP packet |
| **Routing** | Mengarahkan packet ke host tujuan di jaringan lain. Packet harus diproses router, yang memilih **best path**. Setiap router yang dilewati disebut **hop** | Router |
| **De-encapsulation** | Host tujuan memeriksa IP header. Jika destination IP cocok dengan IP-nya sendiri, IP header dilepas dan Layer 4 PDU diteruskan ke layanan yang tepat di transport layer | **Destination host** |

Transport layer (Layer 4) mengatur pengiriman data antarproses di tiap host. Network layer protocol (IPv4 dan IPv6) mengatur **struktur packet dan cara pemrosesannya** untuk membawa data dari satu host ke host lain. Karena network layer tidak peduli isi data di dalam packet, layer ini bisa membawa packet untuk berbagai jenis komunikasi antar banyak host.

Contoh pada animasi: host `192.168.32.11` mengirim data ke host `192.168.36.5`. Network layer protocol meneruskan transport layer PDU antar host.

### 8.1.2 IP Encapsulation

IP membungkus **segment** dari transport layer (atau data lain) dengan menambahkan **IP header**. Header ini dipakai untuk mengantar packet ke host tujuan.

```
Transport Layer PDU:            [ Segment Header | Data ]
Network Layer PDU (IP Packet):  [ IP Header | Segment Header | Data ]
```

- Encapsulation per layer membuat tiap layer bisa berkembang tanpa memengaruhi layer lain. Segment transport layer bisa dibungkus IPv4, IPv6, atau protokol baru di masa depan.
- IP header diperiksa oleh **Layer 3 device** (router dan Layer 3 switch) sepanjang perjalanan.
- **IP addressing tetap sama** dari source sampai destination, **kecuali** diterjemahkan oleh perangkat yang menjalankan **NAT** untuk IPv4 (NAT dibahas di modul berikutnya).
- Router menjalankan routing protocol dan memeriksa network layer addressing di header packet.
- **Data portion** packet (transport layer PDU yang di-encapsulate) **tidak berubah** selama proses di network layer.

### 8.1.3 Characteristics of IP

IP dirancang sebagai protokol dengan **low overhead**. IP hanya menyediakan fungsi yang dibutuhkan untuk mengantar packet dari source ke destination. IP **tidak melacak dan mengatur aliran packet**. Fungsi itu, jika dibutuhkan, dijalankan protokol di layer lain, terutama **TCP di Layer 4**.

| Karakteristik | Arti |
|---|---|
| **Connectionless** | Tidak ada koneksi dengan tujuan yang dibuat sebelum packet dikirim |
| **Best Effort** | IP pada dasarnya **unreliable** karena pengiriman packet tidak dijamin |
| **Media Independent** | Cara kerjanya tidak bergantung pada media pembawa data (tembaga, fiber, wireless) |

### 8.1.4 Connectionless

IP tidak membuat koneksi end-to-end khusus sebelum data dikirim. Analoginya seperti **mengirim surat** tanpa memberi tahu penerimanya lebih dulu. IP tidak butuh pertukaran control information awal untuk membangun koneksi sebelum packet diteruskan.

### 8.1.5 Best Effort

- IP tidak butuh field tambahan di header untuk menjaga koneksi, sehingga **overhead jauh berkurang**.
- Karena tidak ada koneksi awal, pengirim **tidak tahu** apakah perangkat tujuan ada dan berfungsi, apakah packet diterima, dan apakah tujuan bisa membaca packet itu.
- IP **tidak menjamin** semua packet yang dikirim benar-benar diterima. Pada gambar, packet bergerak cepat di jaringan, tetapi sebagian bisa hilang di jalan.
- Proses pelacakan packet dan jaminan pengiriman diurus **protokol lain**.

### 8.1.6 Media Independent

**Unreliable** berarti IP **tidak mampu mengelola dan memulihkan** packet yang tidak terkirim atau rusak. IP packet membawa informasi lokasi tujuan, tetapi tidak membawa informasi untuk memberi tahu pengirim apakah pengiriman berhasil.

- Packet bisa tiba dalam keadaan **rusak**, **tidak berurutan** (*out of sequence*), atau **tidak tiba sama sekali**.
- IP **tidak menyediakan retransmission** jika terjadi error.
- Packet yang tidak berurutan atau hilang harus diselesaikan oleh aplikasi atau layanan upper layer. Karena itu IP bisa bekerja sangat efisien.
- Di TCP/IP, **reliability adalah tugas TCP** di transport layer.

**Media independent:** IP bekerja terlepas dari media di layer bawah. IP packet bisa dikirim sebagai **sinyal listrik** lewat kabel tembaga (copper Ethernet, copper serial), **sinyal optik** lewat fiber, atau **sinyal radio** lewat wireless. Data link layer yang bertugas mengambil IP packet dan menyiapkannya untuk dikirim lewat media.

Satu karakteristik media yang **diperhatikan** network layer adalah ukuran PDU maksimum yang bisa dibawa media itu, yaitu **MTU** (*maximum transmission unit*).

- Data link layer **meneruskan nilai MTU ke network layer**. Network layer lalu menentukan seberapa besar packet boleh dibuat.
- Saat meneruskan IPv4 packet dari satu media ke media lain dengan **MTU lebih kecil**, perangkat perantara (biasanya router) harus memecah packet. Proses ini disebut **fragmenting** atau **fragmentation**.
- Fragmentation **menimbulkan latency**.
- **IPv6 packet tidak bisa di-fragment oleh router.**

### 8.1.7 Check Your Understanding: IP Characteristics

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which OSI layer sends segments to be encapsulated in an IPv4 or IPv6 packet? | **Transport layer** | Segment adalah PDU transport layer |
| 2 | Which layer is responsible for taking an IP packet and preparing it for transmission over the communications medium? | **Data link layer** | |
| 3 | What is the term for splitting up an IP packet when forwarding it from one medium to another medium with a smaller MTU? | **Fragmentation** | Segmentation terjadi di transport layer |
| 4 | Which delivery method does not guarantee that the packet will be delivered fully without errors? | **Best effort** | |

Nilai yang terekam: **100%**.

---

## 8.2 IPv4 Packet

### 8.2.1 IPv4 Packet Header

IPv4 adalah salah satu network layer communication protocol utama. **IPv4 packet header** memastikan packet terkirim ke perhentian berikutnya dalam perjalanan menuju end device tujuan. Header ini terdiri dari field berisi bilangan biner yang diperiksa oleh proses Layer 3.

### 8.2.2 IPv4 Packet Header Fields

Diagram header protokol dibaca **dari kiri ke kanan, dari atas ke bawah**.

```
|<-- Byte 1 -->|<-- Byte 2 -->|<-- Byte 3 -->|<-- Byte 4 -->|
+------+-------+--------------+-----------------------------+
|Version| IHL  | DS           | Total Length                |
+-------+------+--------------+------+----------------------+
| Identification              | Flag | Fragment Offset      |   20 bytes
+--------------+--------------+------+----------------------+
| Time-to-Live | Protocol     | Header Checksum             |
+--------------+--------------+-----------------------------+
| Source IP Address                                         |
+-----------------------------------------------------------+
| Destination IP Address                                    |
+-----------------------------------------------------------+
| Options dan Padding (jarang dipakai)                      |
+-----------------------------------------------------------+
```

Field penting di IPv4 header:

| Field | Ukuran | Fungsi |
|---|---|---|
| **Version** | 4 bit | Bernilai **0100** untuk menandai packet IPv4 |
| **Differentiated Services (DS / DiffServ)** | 8 bit | Dulu disebut **Type of Service (ToS)**. Menentukan **prioritas** packet. 6 bit pertama adalah **DSCP** (*differentiated services code point*), 2 bit terakhir **ECN** (*explicit congestion notification*) |
| **Time to Live (TTL)** | 8 bit | Membatasi **umur packet**. Nilai awal diset source. **Dikurangi 1** setiap kali diproses router. Jika mencapai **0**, router membuang packet dan mengirim **ICMP Time Exceeded** ke source IP. Karena TTL berubah, router juga harus **menghitung ulang Header Checksum** |
| **Protocol** | 8 bit | Mengidentifikasi **protokol level berikutnya** (jenis payload), agar data diteruskan ke upper-layer protocol yang tepat. Nilai umum: **ICMP (1), TCP (6), UDP (17)** |
| **Header Checksum** | | Mendeteksi **kerusakan pada IPv4 header** |
| **Source IPv4 Address** | 32 bit | IPv4 address pengirim. **Selalu unicast** |
| **Destination IPv4 Address** | 32 bit | IPv4 address tujuan. Bisa **unicast, multicast, atau broadcast** |

Kelompok field lain:

- **Source dan destination IP address** adalah field yang paling sering dirujuk: dari mana packet datang dan ke mana packet pergi. Biasanya alamat ini **tidak berubah** dari source sampai destination.
- **IHL** (*Internet Header Length*), **Total Length**, dan **Header Checksum** dipakai untuk **mengidentifikasi dan memvalidasi** packet.
- **Identification, Flags, dan Fragment Offset** dipakai untuk **melacak fragment** dan menyusun ulang packet yang di-fragment.
- **Options** dan **Padding** jarang dipakai dan di luar cakupan modul ini.

### 8.2.3 Video: Sample IPv4 Headers in Wireshark

Isi video: IPv4 Ethernet packet di Wireshark, control information, dan perbedaan antar-packet. Video tidak terekam di OCR.

### 8.2.4 Check Your Understanding: IPv4 Packet

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What are the two most commonly referenced fields in an IPv4 packet header that indicate where the packet is coming from and where it is going? (Choose two.) | **Source IP address** dan **Destination IP address** | |
| 2 | Which statement is correct about IPv4 packet header fields? | **The source and destination IPv4 addresses remain the same while travelling from source to destination.** | Prioritas diatur DS (bukan TTL). Next level protocol ada di field Protocol (bukan Version). Reorder fragment memakai Identification, Flags, Fragment Offset |
| 3 | Which field is used to detect corruption in the IPv4 header? | **Header Checksum** | |
| 4 | Which field includes common values such as ICMP (1), TCP (6), and UDP (17)? | **Protocol** | |

Nilai yang terekam: **100%**.

---

## 8.3 IPv6 Packet

### 8.3.1 Limitations of IPv4

IPv4 masih dipakai sampai sekarang, tetapi IPv6 nantinya akan menggantikannya. Walaupun sudah banyak protokol tambahan, IPv4 tetap punya **tiga masalah utama**:

| Masalah | Penjelasan |
|---|---|
| **IPv4 address depletion** | Jumlah public address terbatas, sekitar **4 miliar**. Pertumbuhan perangkat ber-IP, koneksi always-on, dan perkembangan wilayah yang belum maju membuat kebutuhan alamat terus naik |
| **Lack of end-to-end connectivity** | **NAT** membuat banyak perangkat berbagi satu public IPv4 address. Akibatnya IPv4 address host internal **tersembunyi**, dan ini bermasalah bagi teknologi yang butuh koneksi end-to-end |
| **Increased network complexity** | NAT memperpanjang umur IPv4, tetapi sebenarnya hanya dimaksudkan sebagai **mekanisme transisi ke IPv6**. NAT menambah kompleksitas, menimbulkan latency, dan menyulitkan troubleshooting |

### 8.3.2 IPv6 Overview

Awal 1990-an, **IETF** (*Internet Engineering Task Force*) mulai mencari pengganti IPv4, dan lahirlah **IPv6**.

| Peningkatan | Penjelasan |
|---|---|
| **Increased address space** | Alamat **128 bit hierarchical**, dibanding IPv4 yang **32 bit** |
| **Improved packet handling** | Header IPv6 **disederhanakan** dengan **lebih sedikit field** |
| **Eliminates the need for NAT** | Public IPv6 address sangat banyak, sehingga NAT antara private dan public address tidak dibutuhkan. Masalah aplikasi yang butuh koneksi end-to-end akibat NAT pun terhindari |

| Versi | Jumlah alamat |
|---|---|
| IPv4 (32 bit) | Sekitar **4,294,967,296** (4 miliar) |
| IPv6 (128 bit) | **340,282,366,920,938,463,463,374,607,431,768,211,456** (**340 undecillion**), kira-kira sebanyak butiran pasir di Bumi |

Tabel skala bilangan dari gambar:

| Nama | Notasi | Nama | Notasi |
|---|---|---|---|
| Thousand | 10^3 | Sextillion | 10^21 |
| Million | 10^6 | Septillion | 10^24 |
| Billion | 10^9 (IPv4: 4 billion) | Octillion | 10^27 |
| Trillion | 10^12 | Nonillion | 10^30 |
| Quadrillion | 10^15 | Decillion | 10^33 |
| Quintillion | 10^18 | Undecillion | 10^36 (IPv6: 340 undecillion) |

### 8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header

Salah satu perbaikan desain terbesar IPv6 adalah **header yang disederhanakan**.

| | IPv4 header | IPv6 header |
|---|---|---|
| Panjang | **Variable**, 20 octet (sampai **60 bytes** jika Options dipakai) | **Fixed 40 octet**, terutama karena panjang source dan destination address IPv6 |
| Jumlah field dasar | **12** (tidak termasuk Options dan Padding) | **8** |

Header IPv6 yang sederhana membuat pemrosesan header **lebih efisien**.

**Tambahan: nasib field IPv4 di IPv6.** Gambar di OCR hanya menampilkan legenda tiga warna (*name kept*, *name and position changed*, *no longer required*), jadi isinya saya susun dari penjelasan 8.3.4:

| Status | Field |
|---|---|
| **Nama tetap** dari IPv4 | Version, Source Address, Destination Address |
| **Nama dan posisi berubah** | DS (ToS) menjadi **Traffic Class**, Total Length menjadi **Payload Length**, Protocol menjadi **Next Header**, TTL menjadi **Hop Limit** |
| **Tidak dibutuhkan lagi** di IPv6 | IHL, Identification, Flags, Fragment Offset, Header Checksum (Options dan Padding juga hilang) |
| **Field baru** | **Flow Label** |

### 8.3.4 IPv6 Packet Header

```
|<-- Byte 1 -->|<-- Byte 2 -->|<-- Byte 3 -->|<-- Byte 4 -->|
+-------+--------------+------------------------------------+
|Version| Traffic Class| Flow Label                         |
+-------+--------------+-------------+----------------------+
| Payload Length              | Next Header | Hop Limit     |
+-----------------------------+-------------+---------------+   40 bytes
| Source IP Address (128 bit)                               |
+-----------------------------------------------------------+
| Destination IP Address (128 bit)                          |
+-----------------------------------------------------------+
```

| Field | Ukuran | Fungsi |
|---|---|---|
| **Version** | 4 bit | Bernilai **0110** untuk menandai packet IPv6 |
| **Traffic Class** | 8 bit | Setara dengan field **DS** di IPv4 |
| **Flow Label** | 20 bit | Packet dengan flow label yang sama mendapat **penanganan yang sama** dari router |
| **Payload Length** | 16 bit | Panjang **bagian data (payload)**. **Tidak termasuk** header IPv6 yang tetap 40 byte |
| **Next Header** | 8 bit | Setara dengan field **Protocol** di IPv4. Menunjukkan jenis payload agar diteruskan ke upper-layer protocol yang tepat |
| **Hop Limit** | 8 bit | **Menggantikan TTL**. Dikurangi 1 oleh tiap router. Jika mencapai **0**, packet dibuang dan **ICMPv6 Time Exceeded** dikirim ke host pengirim |
| **Source IPv6 Address** | 128 bit | IPv6 address host pengirim |
| **Destination IPv6 Address** | 128 bit | IPv6 address host penerima |

- IPv6 **tidak punya Header Checksum**, karena fungsi ini sudah dijalankan di lower layer dan upper layer. Router tidak perlu menghitung ulang checksum saat mengurangi Hop Limit, sehingga **performa jaringan meningkat**.
- IPv6 packet bisa membawa **extension header (EH)** berisi informasi network layer opsional. EH diletakkan **di antara IPv6 header dan payload**, dan dipakai untuk fragmentation, security, dukungan mobility, dan lainnya.

### 8.3.5 Video: Sample IPv6 Headers in Wireshark

Isi video: IPv6 Ethernet packet di Wireshark, control information, dan perbedaan antar-packet. Video tidak terekam di OCR.

### 8.3.6 Check Your Understanding: IPv6 Packet

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which three options are major issues associated with IPv4? (Choose three.) | **Lack of end-to-end connectivity**, **Increased network complexity and Internet routing table expansion**, **IP address depletion** | |
| 2 | Which two options are improvements provided by IPv6 as compared to IPv4? (Choose two.) | **Uses a simpler header to provide improved packet handling** dan **Increased the IP address space** | IPv6 menghapus kebutuhan NAT, bukan menstandarkannya. Header IPv6 lebih sederhana, bukan lebih banyak field |
| 3 | Which is true of the IPv6 header? | **It consists of 40 octets.** | 20 octet dan 12 field adalah ciri IPv4 |
| 4 | Which is true of the IPv6 packet header? | **The Hop Limit field replaces the IPv4 Time to Live field.** | Alamat IPv6 tidak berubah selama perjalanan. Traffic Class yang menggantikan DiffServ |

Nilai yang terekam: **100%**.

Catatan soal 3: OCR sempat merekam opsi *It contains 8 header fields* terpilih. Secara fakta header IPv6 memang punya 8 field dan panjangnya 40 octet. Kunci yang umum beredar memakai **40 octets**.

---

## 8.4 How a Host Routes

### 8.4.1 Host Forwarding Decision

Baik di IPv4 maupun IPv6, packet **selalu dibuat di source host**. Source host harus bisa mengarahkan packet ke tujuan, sehingga end device juga punya **routing table sendiri**.

Host bisa mengirim packet ke:

| Tujuan | Penjelasan |
|---|---|
| **Itself** | Ping ke diri sendiri lewat alamat **127.0.0.1** (IPv4) atau **::1** (IPv6), yang disebut **loopback interface**. Ping loopback menguji **TCP/IP protocol stack** di host |
| **Local host** | Host tujuan berada di **local network yang sama** dan punya **network address yang sama** |
| **Remote host** | Host tujuan berada di **remote network**, dan network address-nya **berbeda** |

Contoh pada gambar: PC1 di jaringan `192.168.10.0/24` terhubung ke PC2 (local host) dan ke remote host di jaringan lain lewat router R1.

**Source end device** yang menentukan apakah tujuan itu local atau remote:

| Versi | Cara menentukan |
|---|---|
| **IPv4** | Source memakai **subnet mask-nya sendiri** bersama IPv4 address-nya dan destination IPv4 address |
| **IPv6** | **Local router mengiklankan** (*advertise*) network address lokal (**prefix**) ke semua perangkat di jaringan |

- Di jaringan rumah atau kantor, perangkat kabel dan wireless saling terhubung lewat **intermediary device** seperti **LAN switch** atau **wireless access point (WAP)**. Local host bisa saling menjangkau **tanpa perangkat tambahan**, dan packet dikirim langsung lewat intermediary device ke tujuan.
- Perangkat di luar local network segment disebut **remote host**. Untuk menjangkaunya dibutuhkan **router dan routing**. **Routing** adalah proses menentukan **best path** ke tujuan.
- Router yang terhubung ke local network segment disebut **default gateway**.

### 8.4.2 Default Gateway

**Default gateway** adalah perangkat jaringan (**router** atau **Layer 3 switch**) yang bisa me-routing trafik ke jaringan lain. Analoginya: jika jaringan adalah sebuah ruangan, default gateway adalah **pintunya**.

Ciri default gateway (biasanya router):

- Punya **local IP address** di range alamat yang sama dengan host lain di local network.
- Bisa **menerima data masuk** ke local network dan **meneruskan data keluar** dari local network.
- Me-routing trafik ke jaringan lain.

Trafik **tidak bisa keluar** dari local network jika tidak ada default gateway, alamat default gateway tidak dikonfigurasi, atau default gateway mati.

### 8.4.3 A Host Routes to the Default Gateway

Routing table host biasanya berisi default gateway.

| Versi | Cara host mendapat alamat default gateway |
|---|---|
| **IPv4** | Dinamis dari **DHCP** (*Dynamic Host Configuration Protocol*) atau dikonfigurasi **manual** |
| **IPv6** | **Diiklankan router**, atau dikonfigurasi manual |

Contoh: PC1 dan PC2 memakai **192.168.10.1** sebagai default gateway. Konfigurasi default gateway membuat **default route** di routing table PC. Default route adalah jalur yang dipakai komputer saat menghubungi remote network. PC1 dan PC2 sama-sama punya default route yang mengirim semua trafik ke remote network lewat R1.

### 8.4.4 Host Routing Tables

Di Windows, routing table host ditampilkan dengan **`route print`** atau **`netstat -r`**. Keduanya menghasilkan output yang sama.

Contoh output untuk PC1 (`192.168.10.10`). Beberapa angka di OCR rusak dan diperbaiki mengikuti pola alamatnya:

```
C:\Users\PC1> netstat -r
(output omitted)
IPv4 Route Table
Active Routes:
Network Destination        Netmask          Gateway       Interface  Metric
          0.0.0.0          0.0.0.0     192.168.10.1   192.168.10.10     25
        127.0.0.0        255.0.0.0         On-link        127.0.0.1    306
        127.0.0.1  255.255.255.255         On-link        127.0.0.1    306
  127.255.255.255  255.255.255.255         On-link        127.0.0.1    306
     192.168.10.0    255.255.255.0         On-link    192.168.10.10    281
    192.168.10.10  255.255.255.255         On-link    192.168.10.10    281
   192.168.10.255  255.255.255.255         On-link    192.168.10.10    281
        224.0.0.0        240.0.0.0         On-link        127.0.0.1    306
        224.0.0.0        240.0.0.0         On-link    192.168.10.10    281
  255.255.255.255  255.255.255.255         On-link        127.0.0.1    306
  255.255.255.255  255.255.255.255         On-link    192.168.10.10    281
(output omitted)
```

Baris pertama (`0.0.0.0 0.0.0.0` lewat `192.168.10.1`) adalah **default route** ke default gateway.

`netstat -r` dan `route print` menampilkan tiga bagian:

| Bagian | Isi |
|---|---|
| **Interface List** | MAC address dan nomor interface dari setiap interface jaringan di host, termasuk adapter Ethernet, Wi-Fi, dan Bluetooth |
| **IPv4 Route Table** | Semua route IPv4 yang diketahui: direct connection, local network, dan local default route |
| **IPv6 Route Table** | Semua route IPv6 yang diketahui: direct connection, local network, dan local default route |

### 8.4.5 Check Your Understanding: How a Host Routes

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which statement about host forwarding decisions is true? | **Local hosts can reach each other without the need of a router.** | Host bisa ping diri sendiri (loopback). Remote host ada di jaringan lain. Routing dijalankan router, bukan switch |
| 2 | Which default gateway statement is true? | **The default gateway address is the IP address of the router on the local network.** | Default gateway ada di local network, bukan switch di remote network. Tidak dibutuhkan untuk mengirim ke host lokal |
| 3 | Which two commands could be entered on a Windows host to view its IPv4 and IPv6 routing table? (Choose two.) | **netstat -r** dan **route print** | |

Nilai yang terekam: percobaan pertama **67%** (belum lulus), percobaan kedua **100%**. Di percobaan pertama, soal 2 dijawab *The default gateway address is the IP address of a switch on a remote network* dan ditandai salah.

---

## 8.5 Router Routing Tables

### 8.5.1 Router Packet Forwarding Decision

Saat host mengirim packet, host memeriksa routing table-nya. Jika tujuan di remote network, packet diteruskan ke **default gateway** (biasanya router lokal).

Saat packet tiba di interface router, router memeriksa **destination IP address** lalu mencari di **routing table**. Routing table berisi daftar network address (**prefix**) yang diketahui dan ke mana packet harus diteruskan. Entri ini disebut **route entry** atau **route**. Router meneruskan packet memakai route entry yang **paling cocok (longest match)**.

Topologi contoh di topik ini:

```
192.168.10.0/24          209.165.200.224/30          10.1.1.0/24
PC1 (.10) ---- G0/0/0 [R1] G0/0/1 (.225) ---- (.226) [R2] ---- PC2 (.10)
                                                    |
                                                 Internet
```

Contoh: PC1 mengirim packet ke `10.1.1.10`.

1. Packet tiba di interface **G0/0/0** R1. R1 **melepas Ethernet header dan trailer** Layer 2.
2. R1 memeriksa destination IPv4 address dan mencari **best match** di routing table. Route entry menunjukkan packet harus diteruskan ke R2.
3. R1 membungkus packet dengan **Ethernet header dan trailer baru**, lalu meneruskannya ke next hop router R2.

Isi routing table R1 yang relevan:

| Route | Next Hop atau Exit Interface |
|---|---|
| 192.168.10.0/24 | G0/0/0 |
| 209.165.200.224/30 | G0/0/1 |
| 10.1.1.0/24 | via R2 |
| Default Route 0.0.0.0/0 | via R2 |

### 8.5.2 IP Router Routing Table

Routing table router menyimpan **tiga jenis route entry**:

| Jenis | Penjelasan | Contoh di R1 |
|---|---|---|
| **Directly-connected networks** | Interface router yang **aktif**. Router menambahkan route ini otomatis saat interface diberi IP address dan diaktifkan. Tiap interface terhubung ke network segment berbeda | **192.168.10.0/24** dan **209.165.200.224/30** |
| **Remote networks** | Jaringan yang terhubung ke router lain. Dipelajari lewat **konfigurasi manual** atau **dynamic routing protocol** | **10.1.1.0/24** (dan Internet) |
| **Default route** | **Gateway of last resort**. Dipakai jika tidak ada match yang lebih baik (lebih panjang) di routing table | Default route ke R2 |

Router mempelajari remote network dengan dua cara:

- **Manually:** dimasukkan sebagai **static route**.
- **Dynamically:** dipelajari otomatis lewat **dynamic routing protocol**.

### 8.5.3 Static Routing

**Static route** adalah route entry yang dikonfigurasi manual. Isinya **remote network address** dan **IP address next hop router**.

```
R1(config)# ip route 10.1.1.0 255.255.255.0 209.165.200.226
                     |-- remote network --|  |-- next hop --|
```

Jika topologi berubah, static route **tidak diperbarui otomatis**. Contoh: jika jalur R1 lewat R2 ke 10.1.1.0/24 putus, R1 harus dikonfigurasi ulang dengan static route baru lewat **R3**, dan R3 juga harus punya route untuk meneruskan packet ke 10.1.1.0/24 lewat R2.

Karakteristik static routing:

- Harus dikonfigurasi **manual**.
- Administrator harus **mengonfigurasi ulang** jika topologi berubah dan route tidak lagi berlaku.
- Cocok untuk **jaringan kecil** dan saat **hanya ada sedikit atau tidak ada redundant link**.

### 8.5.4 Dynamic Routing

**Dynamic routing protocol** membuat router otomatis mempelajari remote network (termasuk default route) dari router lain. Router saling berbagi routing information dan **menyesuaikan diri dengan perubahan topologi** tanpa campur tangan administrator.

Contoh dynamic routing protocol: **OSPF** dan **EIGRP** (*Enhanced Interior Gateway Routing Protocol*).

Contoh pada gambar:

- R1 memakai OSPF untuk memberi tahu R2 tentang jaringan **192.168.10.0/24**.
- R2 memakai OSPF untuk memberi tahu R1 tentang jaringan **10.1.1.0/24**.

Konfigurasi dasar hanya butuh administrator **mengaktifkan directly connected network** di dalam dynamic routing protocol. Setelah itu protokol otomatis:

1. **Discover** remote networks.
2. **Maintain** routing information agar tetap terbaru.
3. **Choose** best path ke jaringan tujuan.
4. **Attempt to find** best path baru jika path sekarang tidak tersedia.

Baik lewat static route maupun dynamic routing, **remote network address** dan **next hop address** dimasukkan ke IP routing table. Jika R1, R2, dan R3 memakai OSPF dan topologi berubah, mereka otomatis mencari **new best path**.

> Router umumnya memakai **kombinasi static route dan dynamic routing protocol**.

### 8.5.5 Video: IPv4 Router Routing Tables

Berbeda dengan routing table host, routing table router **tidak punya judul kolom**. Karena itu arti tiap bagian entri perlu dipelajari. Video tidak terekam di OCR.

### 8.5.6 Introduction to an IPv4 Routing Table

R2 terhubung ke Internet. Administrator mengonfigurasi R1 dengan **default static route** ke R2 untuk tujuan yang tidak punya entri spesifik. R1 dan R2 juga memakai **OSPF** untuk mengiklankan directly connected network.

Perintah **`show ip route`** (privileged EXEC mode) menampilkan IPv4 routing table di router Cisco IOS:

```
R1# show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       ... (output omitted)

Gateway of last resort is 209.165.200.226 to network 0.0.0.0

S*    0.0.0.0/0 [1/0] via 209.165.200.226, GigabitEthernet0/0/1
      10.0.0.0/24 is subnetted, 1 subnets
O        10.1.1.0 [110/2] via 209.165.200.226, 00:02:45, GigabitEthernet0/0/1
      192.168.10.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.168.10.0/24 is directly connected, GigabitEthernet0/0/0
L        192.168.10.1/32 is directly connected, GigabitEthernet0/0/0
      209.165.200.0/24 is variably subnetted, 2 subnets, 2 masks
C        209.165.200.224/30 is directly connected, GigabitEthernet0/0/1
L        209.165.200.225/32 is directly connected, GigabitEthernet0/0/1
R1#
```

Kode di awal setiap entri menunjukkan jenis route atau cara route dipelajari:

| Kode | Arti |
|---|---|
| **L** | Directly connected **local interface IP address** |
| **C** | Directly connected **network** |
| **S** | **Static** route, dikonfigurasi manual oleh administrator |
| **O** | **OSPF** |
| **D** | **EIGRP** |

Membaca output di atas:

- **Directly connected route** dibuat otomatis saat interface diberi IP address dan diaktifkan. Router menambahkan **dua entri**: **C** (jaringannya) dan **L** (IP address interface router itu sendiri, /32). Entri juga menunjukkan **exit interface**. Di R1 ada dua: 192.168.10.0/24 dan 209.165.200.224/30.
- Entri **O 10.1.1.0** dipelajari R1 secara dinamis dari R2 lewat OSPF.
- **Default route** punya network address semua nol, misalnya **0.0.0.0/0**. Static default route diawali kode **S\***.

**Tambahan:** angka dalam kurung siku seperti `[110/2]` adalah **[administrative distance/metric]**. Angka 110 adalah administrative distance OSPF, dan `[1/0]` adalah administrative distance static route (1). Materi ini dibahas lebih dalam di kursus lanjutan.

### 8.5.7 Check Your Understanding: Introduction to Routing

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is the command used on a Cisco IOS router to view the routing table? | **show ip route** | `route print` dan `netstat -r` untuk host Windows |
| 2 | What does a code of "O" indicate next to a route in the routing table? | **A route learned dynamically from OSPF** | |
| 3 | This type of route is also known as a gateway of last resort. | **Default route** | |
| 4 | Which is a characteristic of static routes? | **They are manually configured.** | Static route tidak menyesuaikan diri dengan perubahan topologi dan cocok untuk jaringan dengan sedikit redundant link |
| 5 | True or False? A router can be configured with a combination of both static routes and a dynamic routing protocol. | **True** | Lihat catatan di 8.5.4 |

Nilai yang terekam: **80%** (4 dari 5). Halaman review menampilkan soal 5 dengan jawaban benar **True**, dan sebelumnya tanda pilihan terbaca di **False**. Kemungkinan soal 5 yang salah.

---

## 8.6 Module Practice and Quiz

### 8.6.1 What did I learn in this module?

**Network Layer Characteristics**

- Network layer (Layer 3) memungkinkan end device bertukar data antarjaringan. Protokol utamanya **IPv4 dan IPv6**. Ada juga routing protocol **OSPF** dan messaging protocol **ICMP**.
- Empat operasi dasar: **addressing end devices, encapsulation, routing, de-encapsulation**.
- IP membungkus segment dengan IP header. Header diperiksa Layer 3 device (router) sepanjang jalan.
- Karakteristik IP: **connectionless, best effort, media independent**.

**IPv4 Packet**

- Field penting di IPv4 header: **version, DS, header checksum, TTL, protocol, source dan destination IPv4 address**.

**IPv6 Packet**

- IPv6 mengatasi keterbatasan IPv4: **address depletion, lack of end-to-end connectivity, increased network complexity**.
- IPv6 memperluas address space, memperbaiki packet handling, dan menghapus kebutuhan NAT.
- Field di IPv6 header: **version, traffic class, flow label, payload length, next header, hop limit, source dan destination IPv6 address**.

**How a Host Routes**

- Host bisa mengirim packet ke dirinya sendiri, local host, dan remote host.
- IPv4 memakai subnet mask sendiri untuk menentukan lokal atau remote. Di IPv6, router lokal mengiklankan prefix.
- Default gateway adalah router (atau Layer 3 switch) yang me-routing trafik ke jaringan lain. Alamatnya didapat lewat DHCP atau manual (IPv4), atau diiklankan router (IPv6).
- Windows: **`route print`** atau **`netstat -r`**.

**Introduction to Routing**

- Router meneruskan packet berdasarkan **destination IP address** dan route yang **paling cocok (longest match)**.
- Tiga jenis route entry: **directly connected, remote network, default route**.
- Remote network dipelajari secara **manual (static)** atau **dinamis** (OSPF, EIGRP).
- **`show ip route`** menampilkan routing table di router Cisco. Kode: **L, C, S, O, D**.

### Kunci Jawaban Module Quiz

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which command can be used on a Windows host to display the routing table? | **netstat -r** | `show ip route` untuk router Cisco. `tracert` melacak jalur. `netstat -s` menampilkan statistik |
| 2 | What information is added during encapsulation at OSI Layer 3? | **Source and destination IP address** | MAC ditambahkan di Layer 2, port number di Layer 4 |
| 3 | How does the network layer use the MTU value? | **The MTU is passed to the network layer by the data link layer.** | |
| 4 | Which characteristic describes an IPv6 enhancement over IPv4? | **The IPv6 header is simpler than the IPv4 header is, which improves packet handling.** | IPv6 memakai alamat 128 bit **hierarchical** (bukan flat), dan address space-nya jauh lebih dari empat kali IPv4 |
| 5 | Which statement accurately describes a characteristic of IPv4? | **IPv4 has a 32-bit address space.** | Header IPv4 justru punya lebih banyak field dari IPv6. Tidak semua alamat IPv4 bisa diberikan ke host |
| 6 | When a router receives a packet, what information must be examined in order for the packet to be forwarded to a remote destination? | **Destination IP address** | |
| 7 | A computer has to send a packet to a destination host in the same LAN. How will the packet be sent? | **The packet will be sent directly to the destination host.** | Host lokal tidak butuh default gateway |
| 8 | Which IPv4 address can a host use to ping the loopback interface? | **127.0.0.1** | |
| 9 | When a connectionless protocol is in use at a lower layer of the OSI model, how is missing data detected and retransmitted if necessary? | **Upper-layer connection-oriented protocols keep track of the data received and can request retransmission from the upper-level protocols on the sending host.** | IP best effort tidak menjamin pengiriman. Reliability adalah tugas TCP |
| 10 | What was the reason for the creation and implementation of IPv6? | **To relieve IPv4 address depletion** | |
| 11 | Which information is used by routers to forward a data packet toward its destination? | **Destination IP address** | Alamat data link berubah di setiap hop |
| 12 | Which field in an IPv4 packet header will typically stay the same during its transmission? | **Destination Address** | TTL berkurang di setiap router |
| 13 | Which field in an IPv6 packet is used by the router to determine if a packet has expired and should be dropped? | **Hop Limit** | TTL adalah nama field di IPv4 |

Nilai yang terekam: **31%** (4 dari 13). **Belum lulus**, batas lulus 70%. Kuis ini bisa diulang tanpa batas. OCR tidak merekam soal mana saja yang salah. Pada soal 4 tanda pilihan terbaca di opsi *128-bit flat addressing*, yang salah karena IPv6 memakai alamat **hierarchical**.

---

## Poin Kunci untuk Ujian

1. Network layer = **Layer 3**. Protokol utama **IPv4 dan IPv6**, routing protocol **OSPF**, messaging protocol **ICMP**.
2. Empat operasi dasar: **addressing, encapsulation, routing, de-encapsulation**. Encapsulation dilakukan **source**, de-encapsulation dilakukan **destination host**. Setiap router yang dilewati = **hop**.
3. IP address **tidak berubah** dari source ke destination, kecuali lewat **NAT** (IPv4). Data portion packet juga tidak berubah.
4. IP: **connectionless** (tanpa koneksi awal), **best effort** (unreliable, tanpa retransmission), **media independent**.
5. **Reliability adalah tugas TCP** (Layer 4), bukan IP.
6. **MTU diteruskan dari data link layer ke network layer.** Router memecah IPv4 packet (**fragmentation**) jika MTU media berikutnya lebih kecil. Fragmentation menambah latency. **Router tidak mem-fragment IPv6.**
7. IPv4 header: Version **0100**, **DS** (prioritas, dulu ToS: DSCP + ECN), **TTL** (berkurang 1 per router, di 0 dibuang dan dikirim ICMP Time Exceeded), **Protocol** (ICMP 1, TCP 6, UDP 17), **Header Checksum**, source (selalu unicast) dan destination address (32 bit).
8. Field fragment IPv4: **Identification, Flags, Fragment Offset**. Validasi: **IHL, Total Length, Header Checksum**.
9. Masalah IPv4: **address depletion, lack of end-to-end connectivity (NAT), increased network complexity**.
10. IPv6 (dikembangkan **IETF**): **128 bit hierarchical**, header lebih sederhana, **tanpa NAT**. Jumlah alamat: **340 undecillion** (IPv4 sekitar 4 miliar).
11. IPv4 header **20 octet** (sampai 60), **12 field**. IPv6 header **fixed 40 octet**, **8 field**.
12. IPv6 header: Version **0110**, **Traffic Class** (= DS), **Flow Label** (20 bit), **Payload Length** (tanpa header), **Next Header** (= Protocol), **Hop Limit** (= TTL), source dan destination (128 bit). **Tanpa Header Checksum.** Opsi tambahan lewat **extension header**.
13. Host bisa mengirim ke **itself** (loopback **127.0.0.1** atau **::1**), **local host**, dan **remote host**.
14. IPv4 menentukan lokal atau remote dengan **subnet mask sendiri**. Di IPv6, router **mengiklankan prefix**.
15. **Default gateway** = router (atau Layer 3 switch) di local network. Tanpa default gateway, trafik tidak bisa keluar dari local network. Default gateway tidak dibutuhkan untuk host lokal.
16. Default gateway membuat **default route** (0.0.0.0/0) di routing table host. Tampilkan dengan **`route print`** atau **`netstat -r`** (Interface List, IPv4 Route Table, IPv6 Route Table).
17. Router memilih route dengan **longest match** berdasarkan **destination IP address**, lalu membungkus packet dengan frame Layer 2 baru.
18. Tiga jenis route: **directly connected** (C dan L), **remote network** (static atau dynamic), **default route** (gateway of last resort, **S\*** untuk static default).
19. **Static route**: manual (`ip route <network> <mask> <next-hop>`), tidak menyesuaikan diri dengan perubahan topologi, cocok untuk jaringan kecil dengan sedikit redundant link.
20. **Dynamic routing** (OSPF, EIGRP): discover, maintain, choose best path, cari path baru otomatis. Router bisa memakai **kombinasi** static dan dynamic.
21. **`show ip route`** untuk router Cisco. Kode: **L** local, **C** connected, **S** static, **O** OSPF, **D** EIGRP.
