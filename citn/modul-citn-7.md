# Rangkuman Modul 7: Ethernet Switching (Cisco ITN)

Sumber: catatan OCR `modul70-72.md` dan `modul73-75.md` (diambil 5 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Explain how Ethernet operates in a switched network.

| Topic | Topic Objective |
|---|---|
| 7.1 Ethernet Frame | Menjelaskan hubungan sublayer Ethernet dengan field pada frame |
| 7.2 Ethernet MAC Address | Mendeskripsikan Ethernet MAC address |
| 7.3 The MAC Address Table | Menjelaskan cara switch membangun MAC address table dan meneruskan frame |
| 7.4 Switch Speeds and Forwarding Methods | Mendeskripsikan switch forwarding method dan pengaturan port pada Layer 2 switch |

---

## 7.0 Introduction

Dua teknologi LAN yang paling banyak dipakai saat ini adalah **Ethernet** dan **WLAN**. Ethernet mendukung bandwidth sampai **100 Gbps**, dan itu salah satu alasan Ethernet sangat populer. Modul ini berisi lab Wireshark untuk melihat Ethernet frame, lab untuk melihat MAC address perangkat, dan lab untuk melihat MAC address table pada switch.

---

## 7.1 Ethernet Frame

### 7.1.1 Ethernet Encapsulation

Ethernet memakai komunikasi kabel (*wired*): **twisted pair, fiber-optic, dan coaxial**. Teknologi LAN satunya lagi adalah wireless LAN (WLAN).

Ethernet bekerja di **data link layer dan physical layer**. Ethernet adalah keluarga teknologi jaringan yang didefinisikan dalam standar **IEEE 802.2** dan **IEEE 802.3**. Standar Ethernet mendefinisikan protokol Layer 2 sekaligus teknologi Layer 1.

Bandwidth yang didukung Ethernet:

| Mbps | Sebutan |
|---|---|
| 10 Mbps | |
| 100 Mbps | |
| 1000 Mbps | 1 Gbps |
| 10,000 Mbps | 10 Gbps |
| 40,000 Mbps | 40 Gbps |
| 100,000 Mbps | 100 Gbps |

```
Data Link | LLC 802.2
          | 802.3 Ethernet (MAC)
----------+--------------------
Physical  | 802.3 Ethernet
```

### 7.1.2 Data Link Sublayers

Protokol IEEE 802 LAN/MAN, termasuk Ethernet, memakai dua sublayer data link layer (pengulangan dari Modul 6):

| Sublayer | Peran |
|---|---|
| **LLC** (*Logical Link Control*), **IEEE 802.2** | Menjadi penghubung antara networking software di upper layers dan device hardware di lower layers. Menaruh informasi di frame yang mengidentifikasi **network layer protocol** yang dipakai, sehingga beberapa protokol Layer 3 (IPv4 dan IPv6) bisa memakai network interface dan media yang sama |
| **MAC** (*Media Access Control*), misalnya **IEEE 802.3, 802.11, 802.15** | Diimplementasikan di **hardware**. Bertanggung jawab atas **data encapsulation** dan **media access control**. Menyediakan data link layer addressing dan terintegrasi dengan berbagai teknologi physical layer |

```
Network   | Network Layer Protocol
----------+------------------------------------------------------------
Data Link | LLC Sublayer (IEEE 802.2)
          | MAC Sublayer:
          |   Ethernet IEEE 802.3  -> Fast Ethernet, Gigabit Ethernet, dll.
          |   WLAN     IEEE 802.11 -> berbagai jenis komunikasi wireless
          |   WPAN     IEEE 802.15 -> Bluetooth, RFID, dll.
----------+------------------------------------------------------------
Physical  |
```

### 7.1.3 MAC Sublayer

MAC sublayer bertanggung jawab atas **data encapsulation** dan **accessing the media**.

**Data Encapsulation** pada IEEE 802.3:

| Komponen | Penjelasan |
|---|---|
| **Ethernet frame** | Struktur internal Ethernet frame |
| **Ethernet Addressing** | Frame berisi **source MAC address** dan **destination MAC address** untuk mengantar frame dari Ethernet NIC ke Ethernet NIC di **LAN yang sama** |
| **Ethernet Error detection** | Frame berisi trailer **FCS** (*frame check sequence*) untuk mendeteksi error |

**Accessing the Media.** MAC sublayer IEEE 802.3 memuat spesifikasi berbagai standar komunikasi Ethernet di media tembaga dan fiber:

| Standar | Teknologi |
|---|---|
| **IEEE 802.3u** | Fast Ethernet |
| **IEEE 802.3z** | Gigabit Ethernet over Fiber |
| **IEEE 802.3ab** | Gigabit Ethernet over Copper |
| **IEEE 802.3ae** | 10 Gigabit Ethernet over Fiber |

**Legacy Ethernet** yang memakai bus topology atau hub adalah media **shared dan half-duplex**. Ethernet di media half-duplex memakai contention-based access method **CSMA/CD** (*carrier sense multiple access/collision detection*). CSMA/CD memastikan hanya satu perangkat yang mengirim pada satu waktu, mendeteksi collision ketika lebih dari satu perangkat mengirim bersamaan, dan menyediakan **back-off algorithm** untuk pengiriman ulang.

Ethernet LAN sekarang memakai **switch yang bekerja full-duplex**. Komunikasi full-duplex lewat switch **tidak butuh access control CSMA/CD**.

### 7.1.4 Ethernet Frame Fields

| Ukuran | Nilai |
|---|---|
| Minimum Ethernet frame | **64 bytes** |
| Expected maximum | **1518 bytes** |

Ukuran ini dihitung dari field **Destination MAC Address sampai FCS**. Field **Preamble tidak dihitung**.

- Frame bisa lebih besar jika ada kebutuhan tambahan seperti **VLAN tagging** (di luar cakupan kursus ini).
- Frame **kurang dari 64 bytes** disebut **collision fragment** atau **runt frame**, dan otomatis dibuang oleh perangkat penerima.
- Frame dengan data **lebih dari 1500 bytes** disebut **jumbo** atau **baby giant frame**. Jumbo frame umumnya didukung oleh switch dan NIC Fast Ethernet dan Gigabit Ethernet.
- Frame yang lebih kecil dari minimum atau lebih besar dari maksimum akan **di-drop** oleh penerima. Frame seperti ini biasanya akibat collision atau sinyal yang tidak diinginkan, sehingga dianggap **invalid**.

```
|<------------------------------ 64-1518 bytes ------------------------------>|
+-----------+-------------+-------------+-------------+--------------+---------+
| Preamble  | Destination | Source      | Type /      | Data         | FCS     |
| and SFD   | MAC Address | MAC Address | Length      |              |         |
| 8 bytes   | 6 bytes     | 6 bytes     | 2 bytes     | 46-1500 bytes| 4 bytes |
+-----------+-------------+-------------+-------------+--------------+---------+
  (tidak dihitung dalam ukuran frame)
```

| Field | Ukuran | Fungsi |
|---|---|---|
| **Preamble** dan **Start Frame Delimiter (SFD)** | 7 bytes + 1 byte | Sinkronisasi antara pengirim dan penerima. Delapan byte pertama ini menarik perhatian node penerima, intinya memberi tahu penerima untuk **bersiap menerima frame baru**. SFD juga disebut **Start of Frame** |
| **Destination MAC Address** | 6 bytes | Identitas penerima yang dituju. Alamat di frame dibandingkan dengan MAC address perangkat. Jika cocok, frame diterima. Bisa berupa **unicast, multicast, atau broadcast** |
| **Source MAC Address** | 6 bytes | Identitas NIC atau interface asal frame |
| **Type / Length** | 2 bytes | Mengidentifikasi **upper layer protocol** yang di-encapsulate. Nilai umum (hex): **0x800 = IPv4**, **0x86DD = IPv6**, **0x806 = ARP**. Field ini juga disebut **EtherType**, Type, atau Length |
| **Data** | 46 - 1500 bytes | Data ter-encapsulate dari layer atas, berupa Layer 3 PDU, umumnya IPv4 packet. Jika packet terlalu kecil, ditambahkan bit **pad** agar frame mencapai minimum 64 bytes |
| **Frame Check Sequence (FCS)** | 4 bytes | Mendeteksi error memakai **CRC** (*cyclic redundancy check*). Pengirim menaruh hasil CRC di FCS. Penerima menghitung CRC lagi. Jika cocok, tidak ada error. Jika tidak cocok, data berubah dan **frame di-drop**. Perubahan data bisa disebabkan gangguan sinyal listrik yang merepresentasikan bit |

### 7.1.5 Check Your Understanding: Ethernet Switching

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which part of an Ethernet Frame uses a pad to increase the frame field to at least 64 bytes? | **Data field** | Pad ditambahkan ke field Data jika packet terlalu kecil |
| 2 | Which part of an Ethernet frame detects errors in the frame? | **Frame Check Sequence** | FCS memakai CRC |
| 3 | Which part of an Ethernet Frame describes the higher-layer protocol that is encapsulated? | **EtherType** | Field Type/Length, misalnya 0x800 untuk IPv4 |
| 4 | Which part of an Ethernet Frame notifies the receiver to get ready for a new frame? | **Preamble** | Preamble dipakai untuk sinkronisasi dan memberi tahu penerima agar bersiap |
| 5 | Which data link sublayer controls the network interface through software drivers? | **LLC** | LLC adalah bagian software (driver NIC). MAC ada di hardware |
| 6 | Which data link sublayer works with the upper layers to add application information for delivery of data to higher level protocols? | **LLC** | LLC berkomunikasi dengan upper layers |
| 7 | What is a function of the MAC sublayer? (Choose three.) | **Controls access to the media**, **Uses CSMA/CD or CSMA/CA to support Ethernet technology**, **Checks for errors in received bits** | "Communicates between software at upper layers..." dan "Allows multiple Layer 3 protocols..." adalah fungsi LLC |

Catatan: nilai kuis ini tidak terekam. Pada soal 7 yang terekam terpilih adalah *Allows multiple Layer 3 protocols to use the same network interface and media* dan *Controls access to the media*. Opsi pertama adalah fungsi **LLC**, jadi soal ini kemungkinan salah.

### 7.1.6 Lab: Use Wireshark to Examine Ethernet Frames

- Part 1: Examine the Header Fields in an Ethernet II Frame.
- Part 2: Use Wireshark to Capture and Analyze Ethernet Frames.

Inti skenario: saat upper layer protocol berkomunikasi, data turun melewati layer OSI dan di-encapsulate menjadi Layer 2 frame. Jika protokolnya TCP/IP dan media access-nya Ethernet, encapsulation Layer 2 yang dipakai adalah **Ethernet II**, yang umum di lingkungan LAN. Lembar lab ada di `pdf/7.1.6-lab---use-wireshark-to-examine-ethernet-frames...pdf`.

---

## 7.2 Ethernet MAC Address

### 7.2.1 MAC Address and Hexadecimal

- **IPv4 address** ditulis dalam desimal (basis 10) dan biner (basis 2).
- **IPv6 address** dan **Ethernet address** ditulis dalam **hexadecimal** (basis 16).
- Hexadecimal memakai angka **0 sampai 9** dan huruf **A sampai F**.
- Ethernet MAC address adalah nilai biner **48 bit**. Satu digit hex mewakili **4 bit**, jadi 48 bit cukup ditulis dengan **12 digit hex**.

Tabel 0 sampai F (diisi dari nilai standar karena tabel di OCR rusak):

| Decimal | Binary | Hex | | Decimal | Binary | Hex |
|---|---|---|---|---|---|---|
| 0 | 0000 | 0 | | 8 | 1000 | 8 |
| 1 | 0001 | 1 | | 9 | 1001 | 9 |
| 2 | 0010 | 2 | | 10 | 1010 | A |
| 3 | 0011 | 3 | | 11 | 1011 | B |
| 4 | 0100 | 4 | | 12 | 1100 | C |
| 5 | 0101 | 5 | | 13 | 1101 | D |
| 6 | 0110 | 6 | | 14 | 1110 | E |
| 7 | 0111 | 7 | | 15 | 1111 | F |

Satu byte (8 bit), yaitu biner `00000000` sampai `11111111`, ditulis dalam hex sebagai **00 sampai FF**. Contoh yang terbaca di OCR: biner `0100 0000` = hex **40** (desimal 64), dan biner `0000 1010` = hex **0A** (desimal 10).

Aturan penulisan hex:

- **Leading zero selalu ditampilkan** untuk melengkapi representasi 8 bit. Contoh: `0000 1010` ditulis **0A**, bukan A.
- Di dokumentasi, hex sering diberi awalan **0x** (misalnya **0x73**) agar tidak tertukar dengan desimal.
- Hex juga bisa ditulis dengan subscript **16**, atau diakhiri huruf **H** (misalnya **73H**).
- Untuk konversi desimal ke hex atau sebaliknya, ubah dulu ke **biner**, lalu dari biner ke basis tujuan.

### 7.2.2 Ethernet MAC Address

Di Ethernet LAN, setiap perangkat terhubung ke media yang sama. **MAC address** dipakai untuk mengidentifikasi perangkat (NIC) sumber dan tujuan secara fisik di **local network segment**. MAC addressing adalah cara identifikasi perangkat di data link layer.

- Panjang: **48 bit** = **12 digit hex** = **6 bytes**.
- Setiap MAC address harus **unik** untuk tiap perangkat atau interface Ethernet.
- Vendor perangkat Ethernet wajib mendaftar ke **IEEE** untuk mendapat kode unik 6 digit hex (24 bit atau 3 byte) yang disebut **OUI** (*organizationally unique identifier*).

Saat vendor memberi MAC address ke perangkat:

1. Pakai **OUI** miliknya sebagai **6 digit hex pertama**.
2. Beri nilai unik pada **6 digit hex terakhir** (*vendor assigned*).

```
| Organizationally Unique Identifier (OUI) | Vendor Assigned |
|        Byte 1 - Byte 2 - Byte 3          | Byte 4 - 5 - 6  |
|               00-60-2F                   |    3A-07-BC     |
```

Contoh: IEEE memberi Cisco OUI **00-60-2F**. Cisco mengonfigurasi kode vendor unik **3A-07-BC**. MAC address perangkat itu menjadi **00-60-2F-3A-07-BC**.

Vendor bertanggung jawab memastikan tidak ada perangkatnya yang memakai MAC address sama. Meski begitu, **duplicate MAC address** tetap bisa terjadi karena kesalahan produksi, kesalahan pada beberapa metode implementasi virtual machine, atau modifikasi lewat software. Solusinya mengganti NIC atau mengubah MAC address lewat software.

### 7.2.3 Frame Processing

MAC address kadang disebut **burned-in address (BIA)** karena ditanam permanen (*hard coded*) di **ROM** pada NIC.

> Pada OS dan NIC modern, MAC address **bisa diubah lewat software**. Ini bisa dipakai untuk masuk ke jaringan yang memfilter berdasarkan BIA. Akibatnya, filtering atau kontrol trafik berdasarkan MAC address **tidak lagi seaman dulu**.

Saat komputer menyala, NIC menyalin MAC address dari **ROM ke RAM**. Saat mengirim pesan ke jaringan Ethernet, Ethernet header berisi:

- **Source MAC address:** MAC address NIC perangkat sumber.
- **Destination MAC address:** MAC address NIC perangkat tujuan.

Proses saat NIC menerima frame:

1. NIC memeriksa **destination MAC address** dan membandingkannya dengan MAC address fisik yang tersimpan di **RAM**.
2. **Tidak cocok:** frame **dibuang** (*discard*). Pada animasi, perangkat lain berkata "This is not addressed to me. I shall ignore it."
3. **Cocok:** frame diteruskan naik ke layer OSI untuk proses **de-encapsulation**.

NIC juga menerima frame jika destination MAC-nya **broadcast**, atau **multicast** dari grup yang diikuti host tersebut.

Setiap perangkat yang menjadi sumber atau tujuan Ethernet frame punya Ethernet NIC dan MAC address. Ini termasuk workstation, server, printer, perangkat mobile, dan **router**.

### 7.2.4 Unicast MAC Address

Di Ethernet ada MAC address berbeda untuk komunikasi Layer 2 **unicast, broadcast, dan multicast**.

**Unicast MAC address** adalah alamat unik yang dipakai saat frame dikirim dari **satu perangkat ke satu perangkat tujuan**.

Contoh pada animasi: Source Host (IP `192.168.1.5`, MAC `00-07-E9-63-CE-53`) meminta halaman web dari Server (IP `192.168.1.200`, MAC `00-07-E9-42-AC-28`).

| Dest MAC | Source MAC | Source IP | Dest IP | User Data | Trailer |
|---|---|---|---|---|---|
| 00-07-E9-42-AC-28 | 00-07-E9-63-CE-53 | 192.168.1.5 | 192.168.1.200 | ... | ... |

Agar unicast packet bisa dikirim dan diterima, **destination IP address** harus ada di header IP packet dan **destination MAC address** yang sesuai harus ada di header Ethernet frame. Gabungan keduanya mengantar data ke satu host tujuan.

| Proses mencari destination MAC address | Untuk |
|---|---|
| **ARP** (*Address Resolution Protocol*) | IPv4 |
| **ND** (*Neighbor Discovery*) | IPv6 |

> **Source MAC address selalu unicast.**

### 7.2.5 Broadcast MAC Address

Ethernet broadcast frame **diterima dan diproses oleh semua perangkat** di Ethernet LAN. Ciri-cirinya:

- Destination MAC address **FF-FF-FF-FF-FF-FF** (48 angka satu dalam biner).
- **Di-flood ke semua port switch kecuali port asal** (*incoming port*).
- **Tidak diteruskan oleh router.**

Jika data yang di-encapsulate adalah **IPv4 broadcast packet**, destination IPv4 address-nya berisi semua angka 1 di **host portion**. Artinya semua host di jaringan lokal itu (**broadcast domain**) menerima dan memproses packet tersebut.

Contoh pada animasi:

| Dest MAC | Source MAC | Source IP | Dest IP | User Data | Trailer |
|---|---|---|---|---|---|
| FF-FF-FF-FF-FF-FF | 00-07-E9-63-CE-53 | 192.168.1.5 | 192.168.1.255 | ... | ... |

- **DHCP for IPv4** adalah contoh protokol yang memakai Ethernet broadcast dan IPv4 broadcast address.
- Tidak semua Ethernet broadcast membawa IPv4 broadcast packet. **ARP Request** tidak memakai IPv4, tetapi pesan ARP dikirim sebagai Ethernet broadcast.

### 7.2.6 Multicast MAC Address

Ethernet multicast frame diterima dan diproses oleh **sekelompok perangkat** di Ethernet LAN yang tergabung dalam **multicast group** yang sama. Ciri-cirinya:

- Destination MAC address diawali **01-00-5E** jika data yang di-encapsulate adalah **IPv4 multicast packet**, dan **33-33** jika **IPv6 multicast packet**.
- Ada multicast MAC address lain yang dicadangkan untuk data non-IP, misalnya **STP** (*Spanning Tree Protocol*) dan **LLDP** (*Link Layer Discovery Protocol*).
- **Di-flood ke semua port switch kecuali port asal**, kecuali jika switch dikonfigurasi **multicast snooping**.
- **Tidak diteruskan oleh router**, kecuali router dikonfigurasi untuk me-routing multicast packet.

Jika data yang di-encapsulate adalah IP multicast packet, anggota grup diberi **multicast group IP address**:

| Versi | Range multicast address |
|---|---|
| IPv4 | **224.0.0.0 sampai 239.255.255.255** |
| IPv6 | Diawali **ff00::/8** |

Multicast address mewakili sekelompok alamat (kadang disebut **host group**), jadi **hanya bisa dipakai sebagai destination**. Source selalu unicast. Multicast IP address juga butuh **multicast MAC address** yang sesuai, yang dibentuk dari informasi alamat IPv4 atau IPv6 multicast-nya.

Contoh pada animasi:

| Dest MAC | Source MAC | Source IP | Dest IP | User Data | Trailer |
|---|---|---|---|---|---|
| 01-00-5E-00-00-C8 | 00-07-E9-63-CE-53 | 192.168.1.5 | 224.0.0.200 | ... | ... |

**Tambahan:** perhatikan `C8` di akhir MAC sama dengan `200` di akhir IP (C8 hex = 200 desimal). Bagian belakang multicast MAC diambil dari bit-bit multicast IP address.

**Tambahan: ringkasan tiga jenis MAC address**

| Jenis | Destination MAC | Diteruskan switch | Diteruskan router |
|---|---|---|---|
| **Unicast** | MAC unik satu perangkat | Ke port tujuan (atau di-flood jika belum dikenal) | Router menerima frame yang ditujukan ke MAC-nya, lalu membuat frame baru untuk hop berikutnya |
| **Broadcast** | FF-FF-FF-FF-FF-FF | Flood ke semua port kecuali port asal | **Tidak** |
| **Multicast** | 01-00-5E-... (IPv4), 33-33-... (IPv6) | Flood ke semua port kecuali port asal, kecuali ada multicast snooping | Tidak, kecuali dikonfigurasi multicast routing |

### 7.2.7 Lab: View Network Device MAC Addresses

- Part 1: Set Up the Topology and Initialize Devices.
- Part 2: Configure Devices and Verify Connectivity.
- Part 3: Display, Describe, and Analyze Ethernet MAC Addresses.

Topologi: PC-A terhubung ke switch S1 port F0/6. S1 memakai interface **VLAN 1** dengan IP `192.168.1.2/255.255.255.0`. Switch yang dipakai Cisco Catalyst 2960 dengan Cisco IOS Release 15.2(2) (lanbasek9 image), dan switch harus dalam kondisi tanpa startup configuration. Lembar lab ada di `pdf/7.2.7-lab---view-network-device-mac-addresses...pdf`.

---

## 7.3 The MAC Address Table

### 7.3.1 Switch Fundamentals

- **Layer 2 Ethernet switch** membuat keputusan forwarding **hanya berdasarkan Layer 2 Ethernet MAC address**.
- Switch **tidak peduli** isi data di dalam frame, entah itu IPv4 packet, pesan ARP, atau IPv6 ND packet.
- Switch memeriksa **MAC address table** untuk setiap frame. Ini berbeda dengan **legacy hub** yang mengulang bit ke semua port kecuali port asal.
- Saat switch baru dinyalakan, MAC address table-nya **kosong**.

> **MAC address table** kadang disebut **CAM table** (*content addressable memory*). Di kursus ini dipakai istilah MAC address table.

Topologi contoh di topik ini (MAC address dipendekkan untuk demonstrasi):

| Port | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| PC | PC-A | PC-B | PC-C | PC-D |
| MAC | 00-0A | 00-0B | 00-0C | 00-0D |

### 7.3.2 Switch Learning and Forwarding

Switch membangun MAC address table secara **dinamis** dengan memeriksa **source MAC address** frame yang masuk di sebuah port. Switch meneruskan frame dengan mencari kecocokan **destination MAC address** di tabel.

**Learn: Examine the Source MAC Address**

| Kondisi | Tindakan switch |
|---|---|
| Source MAC **belum ada** di tabel | Ditambahkan ke tabel bersama **nomor port asal** |
| Source MAC **sudah ada** di port yang sama | **Refresh timer** entri itu diperbarui. Default sebagian besar switch menyimpan entri selama **5 menit** |
| Source MAC sudah ada tetapi **di port berbeda** | Dianggap entri baru. Entri **diganti** dengan MAC yang sama dan port yang lebih baru |

Contoh: PC-A mengirim frame ke PC-D. Switch menambahkan **port 1 = 00-0A** ke tabel.

**Forward: Find the Destination MAC Address**

| Kondisi destination MAC | Tindakan switch |
|---|---|
| Unicast, **ada** di tabel | Diteruskan **hanya ke port yang tercatat** |
| Unicast, **tidak ada** di tabel (**unknown unicast**) | **Di-flood** ke semua port kecuali port asal |
| **Broadcast** atau **multicast** | Di-flood ke semua port kecuali port asal |

Contoh: switch belum punya MAC PC-D, jadi frame dikirim ke **semua port kecuali port 1**.

### 7.3.3 Filtering Frames

Setelah tabel terisi dari source MAC setiap frame, switch bisa **memfilter** frame dan meneruskannya hanya ke **satu port**.

| Langkah | Kejadian | MAC address table |
|---|---|---|
| 1. PC-D to Switch | PC-D membalas PC-A. Switch melihat MAC PC-D masuk di port 4 lalu mencatatnya | 1 = 00-0A, **4 = 00-0D** |
| 2. Switch to PC-A | MAC PC-A sudah ada di tabel, jadi frame difilter dan dikirim **hanya lewat port 1** | tetap |
| 3. PC-A to Switch to PC-D | PC-A mengirim frame lagi. Timer 5 menit untuk entri PC-A **di-reset**. MAC PC-D ada di tabel, jadi frame dikirim **hanya lewat port 4** | tetap, timer diperbarui |

### 7.3.4 Video: MAC Address Tables on Connected Switches

**Satu port switch bisa punya banyak MAC address.** Ini umum terjadi saat switch terhubung ke switch lain. Switch membuat entri terpisah untuk setiap frame yang masuk dengan source MAC berbeda.

Isi video: cara switch membangun MAC address table, dan cara switch meneruskan frame berdasarkan isi tabelnya. Pada contoh, S1 dan S2 saling terhubung dan PC-A (00-0A) mengirim frame ke PC-B (00-0B). Video tidak terekam di OCR.

### 7.3.5 Video: Sending the Frame to the Default Gateway

Jika tujuan berada di **remote network**, Ethernet frame tidak bisa dikirim langsung ke perangkat tujuan. Frame dikirim ke **MAC address default gateway (router)**.

Isi IP packet pada video:

| Arah | Source IP | Destination IP |
|---|---|---|
| PC-A ke remote host | IP PC-A | IP remote host |
| Balasan | IP remote host | IP PC-A |

Isi video: tindakan switch saat destination MAC tidak ada di tabelnya, dan saat source MAC tidak ada di tabelnya. Video tidak terekam di OCR.

### 7.3.6 Activity: Switch It!

Aktivitas ini meminta kamu menentukan ke port mana switch meneruskan frame berdasarkan source MAC, destination MAC, dan isi MAC table (port Fa1 sampai Fa12). Gambar soal di OCR rusak, jadi skenario per soal tidak bisa disusun ulang. Hasil yang terekam: **"Incorrect. In question 1, the port(s) that you selected is(are) not correct."**

Langkah menjawab untuk setiap skenario:

1. **Cek source MAC.** Jika belum ada di MAC table, switch menambahkannya bersama port asal. Pilih pernyataan *"Switch adds the source MAC address which is currently not in the MAC address table"*.
2. **Cek destination MAC.**
   - **FF-FF-FF-FF-FF-FF:** broadcast, dikirim ke **semua port kecuali port asal**.
   - Unicast yang **ada** di tabel: dikirim ke **port itu saja** (*sent to specific port only*).
   - Unicast yang **tidak ada** di tabel: **di-flood ke semua port kecuali port asal**.
   - **Tambahan:** unicast yang tercatat di **port yang sama dengan port asal** akan **di-drop**, karena tujuan ada di segmen yang sama. Ini kasus untuk opsi *Frame is a unicast frame but it will be dropped at the switch*.
3. Saat memilih port, **jangan centang port asal frame**. Ini kesalahan yang paling sering pada soal flooding.

### 7.3.7 Lab: View the Switch MAC Address Table

- Part 1: Build and Configure the Network.
- Part 2: Examine the Switch MAC Address Table.

Lembar lab ada di `pdf/7.3.7-lab---view-the-switch-mac-address-table...pdf`.

---

## 7.4 Switch Speeds and Forwarding Methods

### 7.4.1 Frame Forwarding Methods on Cisco Switches

Switch Cisco punya dua frame forwarding method:

| Method | Cara kerja |
|---|---|
| **Store-and-forward switching** | Menerima **seluruh frame** dan menghitung **CRC**. CRC memakai rumus matematis berdasarkan jumlah bit 1 di frame untuk menentukan ada tidaknya error. Jika CRC valid, switch mencari destination address untuk menentukan outgoing interface, lalu meneruskan frame |
| **Cut-through switching** | Meneruskan frame **sebelum frame diterima seluruhnya**. Minimal destination address harus dibaca dulu sebelum frame diteruskan |

Keunggulan store-and-forward:

- Memeriksa error **sebelum** frame diteruskan. Frame yang error **dibuang**, sehingga bandwidth tidak terbuang untuk data rusak.
- **Wajib untuk analisis QoS** (*quality of service*) di converged network yang butuh klasifikasi frame untuk prioritas trafik. Contoh: stream data **VoIP** harus diprioritaskan di atas trafik web browsing.

### 7.4.2 Cut-Through Switching

Pada cut-through, switch langsung bertindak begitu data diterima walaupun transmisi belum selesai. Switch hanya mem-buffer bagian frame yang cukup untuk membaca **destination MAC address**, yang ada di **6 byte pertama setelah preamble**. Switch mencari alamat itu di switching table, menentukan outgoing port, lalu meneruskan frame. **Tidak ada error checking.**

Dua varian cut-through:

| Varian | Cara kerja | Karakter |
|---|---|---|
| **Fast-forward switching** | Langsung meneruskan setelah membaca destination address | **Latency paling rendah**. Kadang frame error ikut diteruskan, tetapi jarang, dan NIC tujuan akan membuangnya. Latency diukur dari bit pertama diterima sampai bit pertama dikirim. Ini metode cut-through yang **paling umum** |
| **Fragment-free switching** | Menyimpan **64 byte pertama** frame sebelum meneruskan | Kompromi antara store-and-forward dan fast-forward. Sebagian besar error dan collision terjadi di 64 byte pertama, jadi pemeriksaan kecil ini memastikan tidak ada collision sebelum frame diteruskan |

Perbandingan:

| Method | Latency | Integrity |
|---|---|---|
| Store-and-forward | Tinggi | Tinggi |
| Fragment-free | Menengah | Menengah |
| Fast-forward | Paling rendah | Rendah |

Beberapa switch menjalankan cut-through **per port** sampai **error threshold** yang ditentukan pengguna tercapai, lalu otomatis pindah ke store-and-forward. Saat error rate turun di bawah threshold, port kembali ke cut-through.

### 7.4.3 Memory Buffering on Switches

Switch bisa mem-buffer frame sebelum meneruskannya, misalnya saat port tujuan sibuk karena **congestion**. Frame disimpan sampai bisa dikirim.

| Method | Penjelasan |
|---|---|
| **Port-based memory** | Frame disimpan di **queue** yang terikat ke port masuk dan port keluar tertentu. Frame baru dikirim setelah semua frame di depannya di queue berhasil dikirim. **Satu frame bisa menunda semua frame** di memori karena port tujuannya sibuk, walaupun frame lain sebenarnya bisa dikirim ke port tujuan yang kosong |
| **Shared memory** | Semua frame disimpan di **buffer bersama** yang dipakai semua port. Jumlah buffer untuk tiap port **dialokasikan secara dinamis**. Frame di buffer dihubungkan secara dinamis ke port tujuan, jadi packet bisa diterima di satu port dan dikirim lewat port lain **tanpa pindah ke queue lain** |

Shared memory buffering juga bisa menyimpan frame yang lebih besar dengan lebih sedikit frame yang di-drop. Ini penting untuk **asymmetric switching**, yaitu data rate berbeda di port yang berbeda. Contoh: server di port 10 Gbps dan PC di port 1 Gbps.

### 7.4.4 Duplex and Speed Settings

Dua pengaturan paling dasar pada port switch adalah **bandwidth** (*speed*) dan **duplex**. Pengaturan ini **harus sama** antara port switch dan perangkat yang terhubung.

| Duplex | Penjelasan |
|---|---|
| **Full-duplex** | Kedua ujung bisa mengirim dan menerima **bersamaan** |
| **Half-duplex** | Hanya **satu ujung** yang bisa mengirim pada satu waktu |

**Autonegotiation** adalah fungsi opsional di sebagian besar switch dan NIC Ethernet. Dua perangkat otomatis menegosiasikan speed dan duplex terbaik. **Full-duplex** dipilih jika keduanya mampu, bersama **bandwidth tertinggi yang didukung keduanya**.

Contoh pada gambar:

| Perangkat | Duplex | Speed |
|---|---|---|
| NIC PC-A | Full atau half | 10 atau 100 Mbps |
| Port 1 switch S2 | Full atau half | 10, 100, atau 1000 Mbps |
| **Hasil autonegotiation** | **Full-duplex** | **100 Mbps** |

> Sebagian besar switch Cisco dan NIC Ethernet default memakai **autonegotiation** untuk speed dan duplex. Port **Gigabit Ethernet hanya bekerja full-duplex**.

**Duplex mismatch** adalah salah satu penyebab masalah performa paling umum di link Ethernet 10/100 Mbps. Ini terjadi saat satu port bekerja half-duplex dan port lainnya full-duplex.

Contoh pada gambar: S1 full-duplex ("I'm full-duplex so I can send whenever I want"), S2 half-duplex ("I'm half-duplex so I can only send when the link is clear, but I am also getting a lot of collisions!"). S2 terus mengalami collision karena S1 mengirim kapan saja.

Penyebab duplex mismatch:

- Salah satu atau kedua port di-reset, dan autonegotiation tidak menghasilkan konfigurasi yang sama.
- Pengguna mengubah konfigurasi di satu sisi link dan lupa mengubah sisi lainnya.

Aturannya: autonegotiation **aktif di kedua sisi**, atau **mati di kedua sisi**. **Best practice:** konfigurasikan kedua port switch Ethernet sebagai **full-duplex**.

### 7.4.5 Auto-MDIX

Dulu koneksi antarperangkat butuh kabel **crossover** atau **straight-through**, tergantung jenis perangkatnya:

| Koneksi | Kabel |
|---|---|
| Perangkat sejenis (*like devices*), misalnya switch-to-switch | **Crossover** |
| Perangkat berbeda jenis (*unlike devices*), misalnya switch-to-router, switch-to-host | **Straight-through** |
| Router-to-host langsung | **Crossover** |

Sebagian besar switch sekarang mendukung fitur **auto-MDIX** (*automatic medium-dependent interface crossover*). Saat aktif, switch **otomatis mendeteksi jenis kabel** yang terpasang di port dan mengonfigurasi interface sesuai kabel itu. Jadi kabel crossover maupun straight-through bisa dipakai di port tembaga 10/100/1000, apa pun perangkat di ujung lainnya.

- Auto-MDIX **aktif secara default** di switch dengan **Cisco IOS Release 12.2(18)SE atau lebih baru**.
- Fitur ini bisa dimatikan. Karena itu, sebaiknya **tetap pakai jenis kabel yang benar** dan jangan bergantung pada auto-MDIX.
- Mengaktifkan kembali: perintah interface configuration **`mdix auto`**.

```
Switch(config)# interface fastethernet 0/1
Switch(config-if)# mdix auto
```

(Contoh nama interface di atas adalah **Tambahan**. Sumber hanya menyebut perintah `mdix auto`.)

### 7.4.6 Check Your Understanding: Switch Speeds and Forwarding Methods

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What are two methods for switching data between ports on a switch? (Choose two.) | **Store-and-forward switching** dan **Cut-through switching** | Store-and-restore, cut-off, dan store-and-supply tidak ada |

Nilai yang terekam: **100%**.

---

## 7.5 Module Practice and Quiz

### 7.5.1 What did I learn in this module?

**Ethernet Frame**

- Ethernet bekerja di **data link layer dan physical layer**. Standar Ethernet mendefinisikan protokol Layer 2 dan teknologi Layer 1.
- Ethernet memakai sublayer **LLC** dan **MAC**. Data encapsulation mencakup Ethernet frame, Ethernet addressing, dan Ethernet error detection.
- Ethernet LAN memakai switch yang bekerja **full-duplex**.
- Field Ethernet frame: **preamble dan SFD, destination MAC, source MAC, EtherType, data, FCS**.

**Ethernet MAC Address**

- Biner memakai 0 dan 1, desimal 0 sampai 9, hexadecimal 0 sampai 9 dan A sampai F.
- MAC address mengidentifikasi NIC sumber dan tujuan di local network segment.
- MAC address = **48 bit = 12 digit hex = 6 bytes**, terdiri dari **OUI 6 digit hex** dan **6 digit hex vendor assigned**.
- Ethernet header berisi source dan destination MAC. Ada MAC address untuk **unicast, broadcast, dan multicast**.

**The MAC Address Table**

- Layer 2 switch membuat keputusan forwarding hanya berdasarkan **MAC address**.
- Switch belajar dari **source MAC** frame masuk dan meneruskan berdasarkan **destination MAC**.
- Jika destination MAC ada di tabel, switch **memfilter** frame dan mengirimnya lewat satu port saja.

**Switch Speeds and Forwarding Methods**

- Forwarding method: **store-and-forward** dan **cut-through** (varian **fast-forward** dan **fragment-free**).
- Memory buffering: **port-based memory** dan **shared memory**.
- Duplex: **full-duplex** dan **half-duplex**. **Autonegotiation** memilih speed dan duplex terbaik, full-duplex jika keduanya mampu.
- **Auto-MDIX** mendeteksi jenis kabel secara otomatis dan menyesuaikan interface.

### Kunci Jawaban Module Quiz

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which two characteristics describe Ethernet technology? (Choose two.) | **It is supported by IEEE 802.3 standards.** dan **It uses unique MAC addresses to ensure that data is sent to the appropriate destination.** | 16 Mbps, IEEE 802.5, dan ring topology adalah ciri Token Ring |
| 2 | What statement describes a characteristic of MAC addresses? | **They must be globally unique.** | MAC address 48 bit (bukan 32), bagian dari Layer 2 PDU, dan tidak di-routing |
| 3 | What is the special value assigned to the first 24 bits of a multicast MAC address transporting an IPv4 packet? | **01-00-5E** | FF-FF-FF adalah awalan broadcast |
| 4 | What will a host on an Ethernet network do if it receives a frame with a unicast destination MAC address that does not match its own MAC address? | **It will discard the frame.** | NIC membandingkan destination MAC dengan MAC di RAM, lalu membuang frame jika tidak cocok |
| 5 | Which network device makes forwarding decisions based on the destination MAC address that is contained in the frame? | **Switch** | Router memakai IP address. Hub dan repeater tidak membuat keputusan forwarding |
| 6 | Which network device has the primary function to send data to a specific destination based on the information found in the MAC address table? | **Switch** | Hanya switch yang punya MAC address table |
| 7 | Which function or operation is performed by the LLC sublayer? | **It communicates with upper protocol layers.** | Encapsulation, menambah header dan trailer, serta media access control adalah tugas MAC |
| 8 | What happens to runt frames received by a Cisco Ethernet switch? | **The frame is dropped.** | Frame di bawah 64 bytes dianggap invalid |
| 9 | What addressing information is recorded by a switch to build its MAC address table? | **The source Layer 2 address of incoming frames** | Switch belajar dari source MAC frame yang masuk |
| 10 | What is auto-MDIX? | **A feature that detects Ethernet cable type** | Menentukan speed dan duplex adalah autonegotiation |
| 11 | What type of address is 01-00-5E-0A-00-02? | **An address that reaches a specific group of hosts** | Awalan 01-00-5E berarti IPv4 multicast |
| 12 | Which statement is true about MAC addresses? | **The first three bytes are used by the vendor assigned OUI.** | MAC ada di hardware (BIA), diatur IEEE (bukan ISO), dan dibutuhkan di LAN |
| 13 | What are the two sizes (minimum and expected maximum) of an Ethernet frame? (Choose two.) | **64 bytes** dan **1518 bytes** | |
| 14 | Which two functions or operations are performed by the MAC sublayer? (Choose two.) | **It is responsible for Media Access Control.** dan **It adds a header and trailer to form an OSI Layer 2 PDU.** | Menambah control information, menjadi driver NIC, dan komunikasi antar layer adalah tugas LLC |

Nilai yang terekam: **50%** (7 dari 14 benar). **Belum lulus**, batas lulus 70%. Kuis ini bisa diulang tanpa batas lewat tombol **Reset**. OCR tidak merekam soal mana saja yang salah. Tanda pilihan di OCR untuk soal 3, 4, dan 11 tidak jelas: pada soal 11 tanda pilihan terbaca di opsi *reaches one specific host* dan *reaches every host in the network*, keduanya salah.

---

## Poin Kunci untuk Ujian

1. Ethernet bekerja di **Layer 1 dan Layer 2**, distandarkan oleh **IEEE 802.2 (LLC)** dan **IEEE 802.3 (MAC)**. Bandwidth 10 Mbps sampai 100 Gbps.
2. **LLC** = software, komunikasi dengan upper layers, mengidentifikasi network layer protocol. **MAC** = hardware, encapsulation, addressing, error detection, media access (CSMA/CD).
3. Ukuran Ethernet frame: **64 sampai 1518 bytes**, dihitung dari Destination MAC sampai FCS. **Preamble tidak dihitung**.
4. Frame < 64 bytes = **runt** atau **collision fragment**, di-drop. Data > 1500 bytes = **jumbo** atau **baby giant**.
5. Field frame: **Preamble (7) + SFD (1)**, **Destination MAC (6)**, **Source MAC (6)**, **Type/Length (2)**, **Data (46-1500)**, **FCS (4)**.
6. EtherType: **0x800 IPv4**, **0x86DD IPv6**, **0x806 ARP**. **Pad** ditambahkan di field Data. **FCS** memakai **CRC**.
7. MAC address = **48 bit = 12 hex = 6 bytes**. **OUI** (3 byte pertama) dari **IEEE**, 3 byte terakhir **vendor assigned**.
8. MAC address = **BIA** di **ROM**, disalin ke **RAM** saat boot. Bisa diubah lewat software, jadi MAC filtering tidak benar-benar aman.
9. NIC membuang frame yang destination MAC-nya tidak cocok, kecuali broadcast atau multicast grupnya.
10. **Source MAC selalu unicast.** ARP untuk IPv4, **ND** untuk IPv6.
11. **Broadcast** = **FF-FF-FF-FF-FF-FF**, di-flood ke semua port kecuali port asal, **tidak diteruskan router**. Contoh: DHCPv4, ARP Request.
12. **Multicast** = **01-00-5E** (IPv4) dan **33-33** (IPv6). IPv4 multicast **224.0.0.0 sampai 239.255.255.255**, IPv6 **ff00::/8**.
13. Switch **belajar dari source MAC**, meneruskan berdasarkan **destination MAC**. Entri default bertahan **5 menit**.
14. Destination unicast yang tidak dikenal = **unknown unicast**, di-flood ke semua port kecuali port asal. Broadcast dan multicast juga di-flood.
15. Satu port switch bisa punya **banyak MAC address**, misalnya port yang terhubung ke switch lain.
16. Ke remote network, frame dikirim ke **MAC default gateway**. IP tujuan tetap IP host remote.
17. **Store-and-forward**: terima seluruh frame, cek CRC, wajib untuk **QoS**. **Cut-through**: baca destination MAC saja, tanpa error checking.
18. **Fast-forward** = latency terendah, cut-through paling umum. **Fragment-free** = simpan **64 byte pertama**, kompromi.
19. Buffering: **port-based** (queue per port, bisa saling menunda) dan **shared memory** (buffer bersama, cocok untuk **asymmetric switching**).
20. **Autonegotiation** memilih full-duplex dan bandwidth tertinggi bersama. Gigabit Ethernet hanya full-duplex. **Duplex mismatch** = satu sisi half, satu sisi full, sehingga terjadi collision.
21. Kabel **crossover** untuk perangkat sejenis dan router-to-host, **straight-through** untuk perangkat berbeda jenis. **Auto-MDIX** mendeteksi kabel otomatis, default aktif sejak IOS **12.2(18)SE**, diaktifkan dengan **`mdix auto`**.
