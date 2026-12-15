# Rangkuman Modul 9: Address Resolution (Cisco ITN)

Sumber: catatan OCR `modul90-93.md` dan `modul94.md` (diambil 13 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Explain how ARP and ND enable communication on a network.

| Topic | Topic Objective |
|---|---|
| 9.1 MAC and IP | Membandingkan peran MAC address dan IP address |
| 9.2 ARP | Mendeskripsikan tujuan ARP |
| 9.3 Neighbor Discovery | Mendeskripsikan cara kerja IPv6 neighbor discovery |

---

## 9.0 Introduction

Host dan router membuat routing table agar bisa mengirim dan menerima data antarjaringan. Pemetaan MAC address dan IP address bisa saja dimasukkan manual oleh administrator, tetapi itu lama dan rawan salah. Karena itu host dan router melakukannya **otomatis** lewat proses **address resolution**.

Walaupun otomatis, prosesnya tetap perlu dipahami, karena kamu mungkin harus melakukan troubleshooting atau jaringanmu diserang **threat actor**. Modul ini berisi beberapa video dan tiga aktivitas Packet Tracer.

---

## 9.1 MAC and IP

### 9.1.1 Destination on Same Network

Kadang host hanya tahu **IP address** tujuan, padahal ia juga butuh **MAC address** tujuan. Di sinilah **address resolution** berperan.

Dua alamat utama perangkat di Ethernet LAN:

| Alamat | Fungsi |
|---|---|
| **Physical address (MAC address)** | Komunikasi **NIC-to-NIC** di Ethernet network yang **sama** |
| **Logical address (IP address)** | Mengirim packet dari source ke destination. Destination IP bisa berada di jaringan yang sama atau di **remote network** |

Layer 2 physical address (Ethernet MAC address) mengantar frame yang berisi IP packet dari satu NIC ke NIC lain di jaringan yang sama. **Jika destination IP berada di jaringan yang sama, destination MAC adalah MAC perangkat tujuan.**

Contoh (MAC address disederhanakan): PC1 mengirim packet ke PC2 di jaringan `192.168.10.0/24`.

| Destination MAC | Source MAC | Source IPv4 | Destination IPv4 |
|---|---|---|---|
| 55-55-55 (PC2) | aa-aa-aa (PC1) | 192.168.10.10 (PC1) | 192.168.10.11 (PC2) |

### 9.1.2 Destination on Remote Network

**Jika destination IP (IPv4 atau IPv6) berada di remote network, destination MAC adalah MAC default gateway**, yaitu interface router.

Topologi contoh:

```
192.168.10.0/24        209.165.200.224/30          10.1.1.0/24
PC1 ---- G0/0/0 [R1] G0/0/1 (.225) ---- (.226) G0/0/1 [R2] G0/0/0 ---- PC2
.10                                                                     .10
aa-aa-aa  bb-bb-bb     cc-cc-cc           dd-dd-dd     ee-ee-ee   55-55-55
```

Router memeriksa **destination IPv4 address** untuk menentukan best path. Saat menerima Ethernet frame, router melepas informasi Layer 2, menentukan next-hop device dari destination IPv4 address, lalu membungkus packet dalam **frame data link baru** untuk interface keluar.

Alamat di setiap link saat PC1 mengirim ke PC2:

| Link | Destination MAC | Source MAC | Source IPv4 | Destination IPv4 |
|---|---|---|---|---|
| PC1 ke R1 | bb-bb-bb (R1 G0/0/0) | aa-aa-aa (PC1) | 192.168.10.10 | 10.1.1.10 |
| R1 ke R2 | dd-dd-dd (R2 G0/0/1) | cc-cc-cc (R1 G0/0/1) | 192.168.10.10 | 10.1.1.10 |
| R2 ke PC2 | 55-55-55 (PC2) | ee-ee-ee (R2 G0/0/0) | 192.168.10.10 | 10.1.1.10 |

Baris ketiga tidak terbaca utuh di OCR, jadi saya lengkapi dari pola gambar. **IP address tidak berubah, MAC address berganti di setiap link.**

- Di setiap link, IP packet dibungkus dalam frame yang sesuai dengan teknologi data link link itu, misalnya Ethernet.
- Jika next-hop device adalah tujuan akhir, destination MAC adalah MAC Ethernet NIC perangkat itu.

Proses yang menghubungkan IP address dengan MAC address di setiap link:

| Versi IP | Proses |
|---|---|
| **IPv4** | **ARP** (*Address Resolution Protocol*) |
| **IPv6** | **ICMPv6 Neighbor Discovery (ND)** |

### 9.1.3 Packet Tracer: Identify MAC and IP Addresses

- Part 1: Gather PDU Information for Local Network Communication.
- Part 2: Gather PDU Information for Remote Network Communication.

Perangkat sudah dikonfigurasi. Kamu mengumpulkan informasi PDU di **simulation mode**, lalu menjawab pertanyaan dari data itu.

Contoh data dari langkah 1d (ping dari 172.16.31.5 ke 172.16.31.2):

| Informasi | Nilai |
|---|---|
| Destination MAC Address | 000C:85CC:1DA7 |
| Source MAC Address | 00D0:D311:C788 |
| Source IP Address | 172.16.31.5 |
| Destination IP Address | 172.16.31.2 |
| At Device | 172.16.31.5 |

Langkahnya: buka Command Prompt di 172.16.31.5, jalankan `ping 172.16.31.2`, pindah ke simulation mode dan ulangi ping, klik PDU untuk melihat tab **OSI Model** dan **Outbound PDU Layer**, lalu klik **Capture / Forward** untuk memindahkan PDU ke perangkat berikutnya. Catat informasinya di setiap perangkat sampai PDU tiba di tujuan.

### 9.1.4 Check Your Understanding: MAC and IP

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What destination MAC address would be included in a frame sent from a source device to a destination device on the same local network? | **The MAC address of the destination device.** | |
| 2 | What destination MAC address would be included in a frame sent from a source device to a destination device on a remote local network? | **The MAC address of the local router interface.** | Frame ke remote network dikirim ke default gateway |
| 3 | What two protocols are used to determine the MAC address of a known destination device IP address (IPv4 and IPv6)? | **ARP** dan **ND** | DNS memetakan nama ke IP. DHCP memberi alamat IP |

Nilai yang terekam: **100%**.

---

## 9.2 ARP

### 9.2.1 ARP Overview

Jaringan IPv4 memakai **ARP** untuk memetakan **IPv4 address ke MAC address**.

Setiap perangkat IP di Ethernet network punya MAC address unik. Frame Ethernet Layer 2 berisi:

- **Destination MAC address:** MAC perangkat tujuan di local network segment yang sama. Jika tujuan di jaringan lain, isinya MAC **default gateway** (router).
- **Source MAC address:** MAC Ethernet NIC host pengirim.

Masalah yang dipecahkan ARP (contoh gambar): host 192.168.1.5 berkata "I need to send information to 192.168.1.7, but I only have the IP address. I don't know the MAC address of the device that has that IP." Host lain di segmen itu: 192.168.1.6 dan 192.168.1.8 (semua /24).

Untuk mengirim packet ke host lain di local IPv4 network, host harus tahu **IPv4 address dan MAC address** tujuan. IPv4 address tujuan biasanya sudah diketahui atau didapat dari nama perangkat, tetapi **MAC address harus dicari**.

ARP punya **dua fungsi dasar**:

1. **Resolving IPv4 addresses to MAC addresses.**
2. **Maintaining a table of IPv4 to MAC address mappings.**

### 9.2.2 ARP Functions

Saat packet akan dibungkus menjadi Ethernet frame, perangkat mencari MAC address yang dipetakan ke IPv4 address di sebuah tabel di memori. Tabel ini disimpan sementara di **RAM** dan disebut **ARP table** atau **ARP cache**.

| Kondisi destination IPv4 | Yang dicari di ARP table |
|---|---|
| **Satu jaringan** dengan source | IPv4 address **perangkat tujuan** |
| **Beda jaringan** dengan source | IPv4 address **default gateway** |

- Setiap baris ARP table mengikat satu IPv4 address dengan satu MAC address. Hubungan ini disebut **map**.
- ARP table menyimpan mapping secara **sementara** (*cache*) untuk perangkat di LAN.
- Jika IPv4 address ditemukan, MAC-nya dipakai sebagai destination MAC di frame.
- Jika **tidak ditemukan**, perangkat mengirim **ARP request**.

### 9.2.3 Video: ARP Request

ARP request dikirim saat perangkat butuh MAC address untuk sebuah IPv4 address dan **belum punya entri** di ARP table-nya.

ARP message dibungkus **langsung di Ethernet frame, tanpa IPv4 header**. Header frame ARP request:

| Field | Isi |
|---|---|
| **Destination MAC** | **Broadcast FF-FF-FF-FF-FF-FF**. Semua Ethernet NIC di LAN harus menerima dan memproses ARP request |
| **Source MAC** | MAC pengirim ARP request |
| **Type** | **0x806**, memberi tahu NIC penerima bahwa data portion frame harus diteruskan ke proses ARP |

- Karena broadcast, ARP request **di-flood switch ke semua port kecuali port asal**.
- Semua NIC di LAN memproses broadcast dan meneruskan ARP request ke OS. Setiap perangkat memeriksa apakah **target IPv4 address** cocok dengan miliknya.
- **Router tidak meneruskan broadcast** ke interface lain.
- Hanya **satu perangkat** yang IPv4 address-nya cocok dengan target. Perangkat lain **tidak membalas**.

### 9.2.4 Video: ARP Operation, ARP Reply

Hanya perangkat dengan target IPv4 address yang membalas dengan **ARP reply**.

| Field | Isi |
|---|---|
| **Destination MAC** | MAC **pengirim ARP request** |
| **Source MAC** | MAC **pengirim ARP reply** |
| **Type** | **0x806** |

- ARP reply bersifat **unicast**, jadi hanya diterima pengirim ARP request.
- Setelah menerima reply, perangkat menambahkan IPv4 address dan MAC address itu ke ARP table. Packet ke IPv4 address tersebut sekarang bisa dibungkus dengan MAC yang sesuai.
- Jika **tidak ada yang membalas**, packet **di-drop** karena frame tidak bisa dibuat.
- Entri ARP table diberi **timestamp**. Jika tidak ada frame dari perangkat itu sebelum timestamp habis, entrinya dihapus.
- Entri **static** bisa ditambahkan manual, tetapi jarang dilakukan. Entri static **tidak kedaluwarsa** dan harus dihapus manual.

> IPv6 memakai proses serupa bernama **ICMPv6 Neighbor Discovery (ND)**, dengan pesan **neighbor solicitation** dan **neighbor advertisement** yang mirip ARP request dan ARP reply.

**Tambahan: ringkasan ARP request vs ARP reply**

| | ARP request | ARP reply |
|---|---|---|
| Jenis | **Broadcast** | **Unicast** |
| Destination MAC | FF-FF-FF-FF-FF-FF | MAC pengirim request |
| Dikirim oleh | Perangkat yang mencari MAC | Pemilik target IPv4 address |
| Type | 0x806 | 0x806 |

### 9.2.5 Video: ARP Role in Remote Communications

Jika destination IPv4 berada di jaringan lain, source harus mengirim frame ke **default gateway** (interface router lokal), memakai **destination MAC router**.

1. IPv4 address default gateway tersimpan di **konfigurasi IPv4 host**.
2. Saat membuat packet, host membandingkan destination IPv4 dengan IPv4 miliknya untuk menentukan apakah keduanya di jaringan Layer 3 yang sama.
3. Jika tujuan **tidak di jaringan yang sama**, host mencari entri **IPv4 default gateway** di ARP table.
4. Jika belum ada, host menjalankan ARP untuk mencari **MAC default gateway**.

### 9.2.6 Removing Entries from an ARP Table

- **ARP cache timer** menghapus entri yang tidak dipakai dalam jangka waktu tertentu. Lamanya tergantung OS. Contoh: Windows versi baru menyimpan entri **15 sampai 45 detik**.
- Entri juga bisa dihapus **manual** dengan perintah. Setelah dihapus, proses ARP request dan ARP reply harus diulang untuk memasukkan mapping lagi.

Contoh gambar: PC-A (192.168.1.110, MAC 00-0A) punya entri `192.168.1.1 → 00:0D` (R1 G0/0/0) di ARP cache-nya, dan akan menghapus entri ini jika tidak dipakai dalam 15 sampai 45 detik.

**Tambahan:** di Windows, entri ARP dihapus dengan `arp -d` (perlu Command Prompt as administrator). Opsi `arp -d` juga muncul di kuis 9.2.10.

### 9.2.7 ARP Tables on Networking Devices

| Perangkat | Perintah |
|---|---|
| Router Cisco | **`show ip arp`** |
| PC Windows 10 | **`arp -a`** |

```
R1# show ip arp
Protocol  Address           Age (min)  Hardware Addr   Type   Interface
Internet  192.168.10.1             -   a0e0.af0d.e140  ARPA   GigabitEthernet0/0/0
Internet  209.165.200.225          -   a0e0.af0d.e141  ARPA   GigabitEthernet0/0/1
Internet  209.165.200.226          1   a03d.6fe1.9d91  ARPA   GigabitEthernet0/0/1
R1#
```

Age `-` menandai IP address milik interface router itu sendiri.

```
C:\Users\PC> arp -a

Interface: 192.168.1.124 --- 0x19
  Internet Address      Physical Address      Type
  192.168.1.1           c8-d7-19-cc-a0-36     dynamic
  192.168.1.101         08-3e-0c-f5-f7-77     dynamic
  192.168.1.110         08-3e-0c-f5-f7-56     dynamic
  192.168.1.112         ac-b3-13-4a-bd-d0     dynamic
  192.168.1.117         08-3e-0c-f5-f7-5c     dynamic
  192.168.1.126         24-77-03-45-5d-c4     dynamic
  192.168.1.146         94-57-a5-0c-5b-02     dynamic
  192.168.1.255         ff-ff-ff-ff-ff-ff     static
  224.0.0.22            01-00-5e-00-00-16     static
  224.0.0.251           01-00-5e-00-00-fb     static
  239.255.255.250       01-00-5e-7f-ff-fa     static
  255.255.255.255       ff-ff-ff-ff-ff-ff     static
```

Angka `0` yang terbaca `@` di OCR sudah saya perbaiki.

**Tambahan: cara membaca output `arp -a`**

- Entri **dynamic** dipelajari lewat ARP.
- Entri **static** dibuat otomatis oleh OS:
  - `192.168.1.255` dan `255.255.255.255` adalah broadcast, sehingga MAC-nya ff-ff-ff-ff-ff-ff.
  - `224.x` dan `239.x` adalah multicast, sehingga MAC-nya diawali 01-00-5e.

Pola ini muncul di Module Quiz soal 3.

### 9.2.8 ARP Issues: ARP Broadcasts and ARP Spoofing

**ARP broadcasts.** ARP request diterima dan diproses semua perangkat di local network. Di jaringan bisnis biasa dampaknya kecil. Namun jika banyak perangkat menyala dan mengakses layanan jaringan bersamaan, performa bisa **turun sebentar** karena ARP broadcast membanjiri media. Setelah broadcast awal selesai dan MAC address sudah dipelajari, dampaknya mengecil.

**ARP spoofing.** Threat actor bisa memakai **ARP spoofing** untuk melakukan **ARP poisoning attack**.

1. Host mengirim ARP request: "I need the MAC address of default gateway, 192.168.1.1."
2. Threat actor membalas dengan ARP reply berisi **MAC miliknya sendiri**: "I will send an ARP reply and pretend to be the default gateway!"
3. Penerima memasukkan **MAC yang salah** ke ARP table, lalu mengirim packet ke threat actor.

Contoh gambar: R1 (192.168.1.1, MAC 00-0D), PC 192.168.1.110 (MAC 00-0A), PC 192.168.1.50 (MAC 00-0C), threat actor 192.168.1.120 (MAC 00-0B).

Switch kelas enterprise punya teknik mitigasi bernama **DAI** (*dynamic ARP inspection*). DAI di luar cakupan kursus ini.

### 9.2.9 Packet Tracer: Examine the ARP Table

- Examine an ARP Request.
- Examine a Switch MAC Address Table.
- Examine the ARP Process in Remote Communications.

Perangkat sudah dikonfigurasi. Informasi PDU dikumpulkan di simulation mode.

### 9.2.10 Check Your Understanding: ARP

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What two functions are provided by ARP? (Choose two.) | **Maintains a table of IPv4 to MAC address mappings** dan **Resolves IPv4 addresses to MAC addresses** | IPv6 memakai ND. Nama domain diurus DNS |
| 2 | Where is the ARP table stored on a device? | **RAM** | |
| 3 | Which statement is true about ARP? | **ARP entries are cached temporarily.** | ARP cache bisa dihapus manual |
| 4 | Which command could be used on a Cisco router to view its ARP table? | **show ip arp** | `arp -a` untuk Windows |
| 5 | What is an attack using ARP? | **ARP poisoning** | |

Nilai yang terekam: **100%**.

---

## 9.3 Neighbor Discovery

### 9.3.1 Video: IPv6 Neighbor Discovery

Jaringan IPv6 memakai **Neighbor Discovery (ND)** untuk mencocokkan IPv6 address dengan MAC address. Video menjelaskan address resolution IPv6 lewat pesan **ICMPv6 neighbor solicitation** dan **neighbor advertisement**. Video tidak terekam di OCR.

### 9.3.2 IPv6 Neighbor Discovery Messages

IPv6 Neighbor Discovery kadang disebut **ND** atau **NDP**. ND menyediakan layanan **address resolution, router discovery, dan redirection** untuk IPv6 memakai **ICMPv6**. ND didefinisikan di **IETF RFC 4861**.

Lima pesan ICMPv6 ND:

| Pesan | Kelompok | Kegunaan |
|---|---|---|
| **Neighbor Solicitation (NS)** | Device-to-device | Address resolution, mirip ARP request |
| **Neighbor Advertisement (NA)** | Device-to-device | Address resolution, mirip ARP reply |
| **Router Solicitation (RS)** | Device-router | Router discovery |
| **Router Advertisement (RA)** | Device-router | Router discovery |
| **Redirect Message** | | Memilih next hop yang lebih baik. Di luar cakupan kursus ini |

- **Device-to-device messaging** (NS dan NA) dipakai antarperangkat, termasuk host dan router, misalnya untuk address resolution.
- **Device-router messaging** (RS dan RA) biasanya dipakai untuk **dynamic address allocation** dan **SLAAC** (*stateless address autoconfiguration*).

### 9.3.3 IPv6 Neighbor Discovery: Address Resolution

Mirip ARP di IPv4, perangkat IPv6 memakai ND untuk mencari MAC address dari IPv6 address yang sudah diketahui. Yang dipakai adalah pesan **ICMPv6 Neighbor Solicitation** dan **Neighbor Advertisement**.

Contoh di jaringan `2001:db8:acad:1::/64`: PC1 (`2001:db8:acad:1::10`) ingin ping PC2 (`2001:db8:acad:1::11`).

1. PC1 mengirim **ICMPv6 Neighbor Solicitation** untuk menanyakan MAC address milik `2001:db8:acad:1::11`.
2. PC2 membalas dengan **ICMPv6 Neighbor Advertisement**: "Hey 2001:db8:acad:1::10, I am 2001:db8:acad:1::11 and my MAC address is f8-94-c3-e4-c5-0A."

Neighbor Solicitation dikirim memakai alamat **Ethernet dan IPv6 multicast khusus**. Dengan begitu NIC penerima bisa menentukan apakah pesan itu untuk dirinya **tanpa harus meneruskannya ke OS**. Ini berbeda dengan ARP request yang broadcast dan harus diproses semua perangkat.

Teks sumber menulis alamat PC2 sebagai `2001:db8:acad::11`, sedangkan gambarnya `2001:db8:acad:1::11`. Yang dipakai di catatan ini alamat dari gambar.

### 9.3.4 Packet Tracer: IPv6 Neighbor Discovery

- Part 1: IPv6 Neighbor Discovery Local Network.
- Part 2: IPv6 Neighbor Discovery Remote Network.

| Device | Interface | IPv6 Address/Prefix | Default Gateway |
|---|---|---|---|
| RTA | G0/0/0 | 2001:db8:acad:1::1/64 | |
| RTA | G0/0/1 | 2001:db8:acad:2::1/64 | |
| PCA1 | | 2001:db8:acad:1::a/64 | fe80::1 |
| PCB1 | | 2001:db8:acad:2::a/64 | fe80::1 |

Langkah awal yang terekam:

1. Di router RTA (CLI, privileged EXEC), jalankan **`show ipv6 neighbors`**. Jika ada entri, hapus dengan **`clear ipv6 neighbors`**.
2. Buka Command Prompt di PCA1.
3. Pindah ke **Simulation Mode** untuk menangkap event.

Aktivitas ini tidak dinilai oleh Packet Tracer.

**Tambahan: padanan perintah ARP dan ND di router Cisco**

| Tujuan | IPv4 (ARP) | IPv6 (ND) |
|---|---|---|
| Melihat tabel | `show ip arp` | `show ipv6 neighbors` |
| Menghapus tabel | `clear arp-cache` | `clear ipv6 neighbors` |

### 9.3.5 Check Your Understanding: Neighbor Discovery

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which two ICMPv6 messages are used in SLAAC? | **Router solicitation** dan **Router advertisement** | SLAAC memakai pesan device-router |
| 2 | Which two ICMPv6 messages are used to determine the MAC address of a known IPv6 address? | **Neighbor solicitation** dan **Neighbor advertisement** | Address resolution memakai pesan device-to-device |
| 3 | To what type of address are ICMPv6 neighbor solicitation messages sent? | **Multicast** | IPv6 tidak memakai broadcast |

Nilai yang terekam: **100%**.

---

## 9.4 Module Practice and Quiz

### 9.4.1 What did I learn in this module?

**MAC and IP**

- MAC address mengantar frame dari NIC ke NIC di jaringan yang sama.
- Tujuan di jaringan yang sama: destination MAC = MAC perangkat tujuan. Tujuan di remote network: destination MAC = MAC **default gateway** (interface router).
- Di setiap link, IP packet dibungkus frame sesuai teknologi data link-nya. Jika next hop adalah tujuan akhir, destination MAC adalah MAC NIC perangkat itu.
- Pemetaan IP ke MAC: **ARP** untuk IPv4, **ICMPv6 ND** untuk IPv6.

**ARP**

- ARP mencari destination MAC perangkat lokal dari IPv4 address-nya. Dua fungsinya: **resolve IPv4 ke MAC** dan **memelihara tabel mapping**.
- ARP request (broadcast) dan ARP reply (unicast) memakai header source MAC, destination MAC, dan type. Hanya pemilik target IPv4 yang membalas.
- Untuk tujuan di jaringan lain, frame dikirim ke default gateway.
- ARP cache timer menghapus entri yang tidak dipakai. Entri juga bisa dihapus manual.
- ARP broadcast bisa memperlambat jaringan. Threat actor bisa memakai **ARP spoofing** untuk **ARP poisoning**.

**Neighbor Discovery**

- IPv6 **tidak memakai ARP**, tetapi ND berbasis ICMPv6.
- Lima pesan ND: **neighbor solicitation, neighbor advertisement, router solicitation, router advertisement, redirect**.

### Kunci Jawaban Module Quiz

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which router component holds the routing table, ARP cache, and running configuration file? | **RAM** | NVRAM menyimpan startup-config. Flash menyimpan IOS. ROM menyimpan bootstrap |
| 2 | What type of information is contained in an ARP table? | **IPv4 address to MAC address mappings** | Route ada di routing table, port switch di MAC address table, nama domain di DNS |
| 3 | A PC is configured to obtain an IPv4 address automatically from network 192.168.1.0/24. The administrator issues `arp -a` and notices an entry of 192.168.1.255 ff-ff-ff-ff-ff-ff. Which statement describes this entry? | **This is a static map entry.** | 192.168.1.255 adalah broadcast address jaringan itu, dan OS membuat entri static untuknya |
| 4 | An analyst believes an attacker is spoofing the MAC address of the default gateway to perform a man-in-the-middle attack. Which command should the analyst use to view the MAC address a host is using to reach the default gateway? | **arp -a** | `netstat -r` dan `route print` menampilkan routing table. `ipconfig /all` menampilkan MAC milik host sendiri |
| 5 | What will a Layer 2 switch do when the destination MAC address of a received frame is not in the MAC table? | **It forwards the frame out of all ports except for the port at which the frame was received.** | Unknown unicast di-flood. Switch tidak mengirim ARP request |
| 6 | Which two ICMPv6 messages are used during the Ethernet MAC address resolution process? (Choose two.) | **Neighbor solicitation** dan **Neighbor advertisement** | Router solicitation dan advertisement dipakai untuk router discovery dan SLAAC |
| 7 | How does the ARP process use an IPv4 address? | **To determine the MAC address of a device on the same network** | ARP tidak mencari MAC host di remote network, tetapi MAC default gateway |
| 8 | What is one function of the ARP protocol? | **Resolving an IPv4 address to a MAC address** | Nama domain diurus DNS. Alamat IPv4 otomatis diberikan DHCP |
| 9 | Which action is taken by a Layer 2 switch when it receives a Layer 2 broadcast frame? | **It sends the frame to all ports except the port on which it received the frame.** | |
| 10 | What addresses are mapped by ARP? | **IPv4 address to a destination MAC address** | |
| 11 | When an IPv4 packet is sent to a host on a remote network, what information is provided by ARP? | **The MAC address of the router interface closest to the sending host** | Yang dicari adalah MAC default gateway |
| 12 | The ARP table in a switch maps which two types of address together? | **Layer 3 address to a Layer 2 address** | IPv4 (Layer 3) ke MAC (Layer 2) |
| 13 | What is the purpose of ARP in an IPv4 network? | **To obtain a specific MAC address when an IP address is known** | MAC address table switch dibangun dari source MAC frame, bukan dari ARP |
| 14 | Which destination address is used in an ARP request frame? | **FFFF.FFFF.FFFF** | ARP request adalah Ethernet broadcast. 255.255.255.255 adalah broadcast IPv4, padahal ARP tidak memakai IPv4 header |

Nilai yang terekam: **29%** (4 dari 14). **Belum lulus**, batas lulus 70%. Kuis ini bisa diulang tanpa batas.

Pilihan yang terbaca salah di OCR:
- **Soal 6:** tanda terbaca di *Router advertisement*.
- **Soal 7:** tanda terbaca di *To determine the network number*.

---

## Poin Kunci untuk Ujian

1. **MAC address** = physical address untuk NIC-to-NIC di jaringan yang sama. **IP address** = logical address dari source ke destination akhir.
2. Tujuan di **jaringan yang sama**: destination MAC = MAC perangkat tujuan. Tujuan di **remote network**: destination MAC = MAC **default gateway** (interface router terdekat).
3. **IP address tetap** dari ujung ke ujung, **MAC address berganti di setiap link**. Router melepas frame lama dan membuat frame baru.
4. IPv4 memakai **ARP**, IPv6 memakai **ICMPv6 ND**.
5. Dua fungsi ARP: **resolve IPv4 ke MAC** dan **memelihara ARP table** (IPv4 ke MAC, Layer 3 ke Layer 2).
6. ARP table = **ARP cache**, disimpan di **RAM**, bersifat **sementara**.
7. Jika tujuan di jaringan lain, host mencari MAC **default gateway** di ARP table, bukan MAC host tujuan.
8. ARP message dibungkus **langsung di Ethernet frame tanpa IPv4 header**, dengan **Type 0x806**.
9. **ARP request = broadcast** (destination MAC **FF-FF-FF-FF-FF-FF** atau FFFF.FFFF.FFFF), di-flood switch ke semua port kecuali port asal, **tidak diteruskan router**.
10. **ARP reply = unicast**, hanya dari pemilik target IPv4, dikirim ke pengirim request. Tanpa reply, packet di-drop.
11. Entri ARP punya **timestamp** dan dihapus jika tidak dipakai (Windows: 15 sampai 45 detik). Entri **static** tidak kedaluwarsa dan dihapus manual.
12. Perintah: **`show ip arp`** (router Cisco), **`arp -a`** (Windows). Di `arp -a`, alamat broadcast dan multicast muncul sebagai entri **static**.
13. Masalah ARP: **ARP broadcast** bisa membanjiri media, dan **ARP spoofing/poisoning** (threat actor menyamar sebagai default gateway). Mitigasinya **DAI**.
14. ND (NDP) memakai **ICMPv6**, didefinisikan di **RFC 4861**. Layanannya: address resolution, router discovery, redirection.
15. Lima pesan ND: **NS, NA** (device-to-device, address resolution), **RS, RA** (device-router, SLAAC), **Redirect**.
16. Neighbor Solicitation dikirim ke alamat **multicast**, sehingga NIC bisa menyaring tanpa melibatkan OS.
17. Switch yang menerima unknown unicast atau broadcast mem-flood frame ke **semua port kecuali port asal**. Switch tidak mengirim ARP request.
