# Rangkuman Modul 6: Data Link Layer (Cisco ITN)

Sumber: catatan OCR `modul60-62.md` dan `modul63-64.md` (diambil 3 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Explain how media access control in the data link layer supports communication across networks.

| Topic | Topic Objective |
|---|---|
| 6.1 Purpose of the Data Link Layer | Menjelaskan tujuan dan fungsi data link layer dalam menyiapkan komunikasi untuk dikirim lewat media tertentu |
| 6.2 Topologies | Membandingkan karakteristik media access control method pada topologi WAN dan LAN |
| 6.3 Data Link Frame | Menjelaskan karakteristik dan fungsi data link frame |

---

## 6.0 Introduction

Setiap jaringan punya komponen fisik dan media yang menghubungkannya. Jenis media yang berbeda butuh informasi yang berbeda tentang data agar data itu bisa diterima dan dipindahkan.

Analogi dari materi: bola golf yang dipukul keras melaju cepat dan jauh di udara. Di dalam air bola itu juga bisa bergerak, tetapi tidak secepat dan sejauh itu kecuali dipukul lebih keras, karena **medium**-nya berbeda. Data juga butuh bantuan untuk berpindah di media yang berbeda, dan bantuan itu diberikan oleh **data link layer**.

---

## 6.1 Purpose of the Data Link Layer

### 6.1.1 The Data Link Layer

Data link layer adalah **Layer 2** pada model OSI. Layer ini menyiapkan network data untuk physical network dan bertanggung jawab atas komunikasi **NIC-to-NIC** (*network interface card to network interface card*).

Fungsi data link layer:

1. Memungkinkan upper layers mengakses media. Protokol upper layer **tidak tahu sama sekali** jenis media yang dipakai untuk meneruskan data.
2. Menerima data, biasanya **Layer 3 packets** (IPv4 atau IPv6), lalu meng-*encapsulate*-nya menjadi **Layer 2 frames**.
3. Mengatur cara data ditempatkan ke media dan diterima dari media.
4. Mempertukarkan frame antar endpoint lewat network media.
5. Menerima data yang ter-*encapsulate* (biasanya Layer 3 packets) dan mengarahkannya ke upper-layer protocol yang tepat.
6. Melakukan **error detection** dan **menolak frame yang rusak** (*corrupt frame*).

**Node** adalah perangkat yang bisa menerima, membuat, menyimpan, atau meneruskan data di sepanjang jalur komunikasi. Node bisa berupa end device (laptop, ponsel) atau intermediary device (Ethernet switch).

Tanpa data link layer, network layer protocol seperti IP harus menyiapkan cara terhubung ke **setiap jenis media** di sepanjang jalur pengiriman. Setiap kali ada teknologi jaringan atau media baru, IP juga harus ikut menyesuaikan diri.

Contoh pada gambar: PC1 (`192.168.1.110`) mengirim ke Web Server (`192.168.1.5`). Data link layer menambahkan **L2 header** berisi **Destination NIC** dan **Source NIC** di depan **L3 IP Packet** (Source IP `192.168.1.110`, Destination IP `192.168.1.5`). Setelah itu informasinya diubah ke format yang didukung physical layer (Layer 1).

### 6.1.2 IEEE 802 LAN/MAN Data Link Sublayers

Standar **IEEE 802 LAN/MAN** berlaku untuk Ethernet LAN, wireless LAN (WLAN), wireless personal area network (WPAN), dan jenis jaringan lokal dan metropolitan lainnya. Data link layer IEEE 802 terdiri dari dua **sublayer**:

| Sublayer | Standar | Fungsi |
|---|---|---|
| **LLC** (*Logical Link Control*) | **IEEE 802.2** | Berkomunikasi antara networking software di upper layers dan device hardware di lower layers. Menaruh informasi di frame yang **mengidentifikasi network layer protocol** yang dipakai. Karena itu beberapa Layer 3 protocol, misalnya IPv4 dan IPv6, bisa memakai network interface dan media yang sama |
| **MAC** (*Media Access Control*) | **IEEE 802.3** (Ethernet), **802.11** (WLAN), **802.15** (WPAN) | Diimplementasikan di **hardware**. Bertanggung jawab atas **data encapsulation** dan **media access control**. Menyediakan **data link layer addressing** dan terintegrasi dengan berbagai teknologi physical layer |

Susunan pada gambar:

```
Network layer   | Network Layer Protocol
----------------+-------------------------------------------------
Data Link       | LLC Sublayer  (IEEE 802.2)
                | MAC Sublayer:
                |   Ethernet IEEE 802.3  -> Fast Ethernet, Gigabit Ethernet, dll.
                |   WLAN     IEEE 802.11 -> berbagai jenis komunikasi wireless
                |   WPAN     IEEE 802.15 -> Bluetooth, RFID, dll.
----------------+-------------------------------------------------
Physical        |
```

- **LLC** mengambil data network protocol (biasanya IPv4 atau IPv6 packet), lalu menambahkan **Layer 2 control information** untuk membantu mengirim packet ke destination node.
- **MAC** mengendalikan NIC dan hardware lain yang mengirim dan menerima data di media LAN/MAN wired atau wireless.

**Data encapsulation** oleh MAC sublayer:

| Fungsi | Penjelasan |
|---|---|
| **Frame delimiting** | Proses framing memberi **delimiter** untuk mengenali field di dalam frame. Bit pembatas ini memberi **sinkronisasi** antara node pengirim dan penerima |
| **Addressing** | Menyediakan source dan destination address untuk mengangkut Layer 2 frame antar perangkat di **shared medium yang sama** |
| **Error detection** | Menyertakan **trailer** untuk mendeteksi transmission error |

MAC sublayer juga menyediakan **media access control** agar banyak perangkat bisa berkomunikasi di **shared (half-duplex) medium**. Komunikasi **full-duplex tidak butuh access control**.

### 6.1.3 Providing Access to Media

Setiap network environment yang dilewati packet dari local host ke remote host bisa punya karakteristik berbeda.

- **Ethernet LAN** biasanya berisi banyak host yang berebut akses ke media (*contending*). MAC sublayer yang menyelesaikan masalah ini.
- **Serial link** hanya berupa koneksi langsung antara dua perangkat, biasanya dua router. Jadi teknik IEEE 802 MAC sublayer tidak diperlukan di sini.

Router interface meng-*encapsulate* packet ke frame yang sesuai, dan setiap link diakses dengan media access control method yang cocok. Dalam satu kali pertukaran packet, bisa ada banyak data link layer dan perpindahan media.

Di setiap **hop**, router menjalankan fungsi Layer 2 berikut:

1. **Accepts** a frame from a medium (menerima frame dari media).
2. **De-encapsulates** the frame (membuka frame).
3. **Re-encapsulates** the packet into a new frame (membungkus packet ke frame baru).
4. **Forwards** the new frame appropriate to the medium of that segment (meneruskan frame baru sesuai media segmen berikutnya).

Contoh pada animasi: router punya **Ethernet interface** ke LAN dan **serial interface** ke WAN. Router menerima frame dari satu media, membukanya sampai **Layer 3 PDU**, membungkus PDU itu ke frame baru, lalu menaruhnya ke media link berikutnya. Data link layer bertanggung jawab mengendalikan perpindahan frame melintasi media.

### 6.1.4 Data Link Layer Standards

- Protokol data link layer umumnya **tidak didefinisikan oleh RFC** (*Request for Comments*), berbeda dengan protokol upper layers TCP/IP.
- **IETF** memelihara protokol dan layanan TCP/IP di upper layers, tetapi **tidak** mendefinisikan fungsi dan operasi **network access layer** TCP/IP.

Organisasi engineering yang mendefinisikan open standards dan protocols untuk network access layer (OSI physical dan data link layers):

- **IEEE** (*Institute of Electrical and Electronics Engineers*)
- **ITU** (*International Telecommunication Union*)
- **ISO** (*International Organization for Standardization*)
- **ANSI** (*American National Standards Institute*)

### Kuis 6.1 (Check Your Understanding)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is another name for the OSI data link layer? | **Layer 2** | |
| 2 | The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.) | **Media Access Control** dan **Logical Link Control** | *Link Control Protocol* dan *Network Control Protocol* adalah pengecoh |
| 3 | What is the responsibility of the MAC sublayer? | **Provides the method to get the frame on and off the media** | Transmit bits adalah tugas physical layer, berkomunikasi dengan Layer 3 adalah tugas LLC |
| 4 | What Layer 2 function does a router perform? (Choose three.) | **Accepts a frame from a medium**, **De-encapsulates the frame**, **Re-encapsulates the packet into a new frame** | Melihat routing table adalah fungsi Layer 3 |
| 5 | The media access control method used depends on which two criteria? | **Topology** dan **Media sharing** | Lihat 6.2: logical topology dan cara media dibagi menentukan metode akses |
| 6 | Which organization defines standards for the network access layer (i.e., the OSI physical and data link layers)? | **IEEE** | IETF hanya untuk upper layers |

Nilai yang terekam: **83%** (lulus). Halaman review yang terekam menandai salah pada soal 2 (memilih *Link Control Protocol*) dan soal 3 (memilih *Transmits the bits on the media*). Setelah itu soal 5 terekam dengan pilihan *Type of data* dan *Topology*. Kemungkinan soal itu yang membuat nilainya 83%, karena pasangan yang benar adalah **Topology** dan **Media sharing**.

---

## 6.2 Topologies

### 6.2.1 Physical and Logical Topologies

Data link layer harus tahu **logical topology** jaringan untuk menentukan apa yang dibutuhkan agar frame bisa berpindah dari satu perangkat ke perangkat lain.

**Topology** adalah susunan atau hubungan antar network device dan interkoneksinya.

| Jenis | Penjelasan |
|---|---|
| **Physical topology** | Menunjukkan **koneksi fisik** dan cara end device serta intermediary device (router, switch, wireless AP) saling terhubung. Bisa mencantumkan **lokasi perangkat**, misalnya nomor ruangan dan posisi di equipment rack. Biasanya berbentuk **point-to-point** atau **star** |
| **Logical topology** | Menunjukkan cara jaringan **memindahkan frame** dari satu node ke node berikutnya. Menampilkan **virtual connections** memakai **device interfaces** dan **Layer 3 IP addressing schemes** |

Data link layer "melihat" **logical topology** saat mengendalikan akses data ke media. Logical topology inilah yang memengaruhi jenis **network framing** dan **media access control** yang dipakai.

Contoh pada gambar:

- **Physical topology** jaringan kecil: Server Room (Rm 2158, berisi Web Server, Email Server, File Server di rack dan shelf), IT Office (Rm 2159), dan ruang kelas Class 1 sampai Class 3 (Rm 2125 sampai 2127), dengan switch S1 sampai S5 dan router R1.
- **Logical topology** jaringan yang sama menampilkan alamat jaringan seperti `192.168.10.0/24`, `192.168.11.0/24`, `192.168.100.0/24`, dan `192.168.101.0/24`, beserta nama interface (G0/0/0, G0/0/1, F0/2, dan seterusnya).

### 6.2.2 WAN Topologies

Tiga physical WAN topology yang umum:

| Topologi | Penjelasan |
|---|---|
| **Point-to-Point** | Topologi WAN paling sederhana dan paling umum. Terdiri dari **satu link permanen** antara dua endpoint |
| **Hub and Spoke** | Versi WAN dari **star topology**. Central site menghubungkan branch sites lewat point-to-point links. Branch site **tidak bisa** bertukar data dengan branch lain tanpa lewat central site |
| **Mesh** | Memberi **high availability**, tetapi setiap end system harus terhubung ke **semua** end system lain. Biaya administrasi dan fisiknya bisa besar. Setiap link pada dasarnya point-to-point ke node lain |

**Hybrid** adalah variasi atau gabungan topologi apa pun. Contohnya **partial mesh**, yaitu hybrid topology di mana sebagian end device saling terhubung, tetapi tidak semuanya.

### 6.2.3 Point-to-Point WAN Topology

- Physical point-to-point topology menghubungkan **dua node secara langsung**. Kedua node tidak perlu berbagi media dengan host lain.
- Dengan serial communications protocol seperti **PPP** (*Point-to-Point Protocol*), node tidak perlu memeriksa apakah frame yang masuk ditujukan untuknya atau untuk node lain. Karena itu logical data link protocol-nya bisa **sangat sederhana**: semua frame di media hanya bisa menuju atau berasal dari dua node itu.
- Point-to-point topology **terbatas pada dua node**.

> Catatan: koneksi point-to-point **lewat Ethernet** tetap mengharuskan perangkat menentukan apakah frame yang masuk ditujukan untuk node itu.

Source dan destination node bisa terhubung **secara tidak langsung** lewat beberapa intermediary device dan jarak geografis yang jauh. Penambahan koneksi fisik perantara **tidak mengubah logical topology**. Logical point-to-point connection-nya tetap sama.

### 6.2.4 LAN Topologies

Di **multiaccess LAN**, end device (node) dihubungkan dengan **star** atau **extended star**.

| Topologi | Penjelasan |
|---|---|
| **Star** | End device terhubung ke satu **central intermediary device**, di sini Ethernet switch. Topologi star awal memakai **Ethernet hub** |
| **Extended Star** | Memperluas star dengan menghubungkan **beberapa Ethernet switch** |

Star dan extended star **mudah dipasang**, **sangat scalable** (mudah menambah dan melepas end device), dan **mudah di-troubleshoot**.

Kadang Ethernet LAN hanya berisi dua perangkat, misalnya dua router yang saling terhubung. Ini contoh Ethernet pada topologi point-to-point.

**Legacy LAN Topologies** (Ethernet awal dan Token Ring):

| Topologi | Penjelasan |
|---|---|
| **Bus** | Semua end system dirangkai satu sama lain dan diberi **terminasi** di setiap ujung. Tidak butuh infrastructure device seperti switch. Legacy Ethernet sering memakai bus dengan **coax** karena murah dan mudah dipasang |
| **Ring** | Setiap end system terhubung ke tetangganya hingga membentuk cincin. **Tidak perlu terminasi**, berbeda dengan bus. Dipakai oleh legacy **FDDI** (*Fiber Distributed Data Interface*) dan **Token Ring** |

Di gambar jaringan, garis lurus biasanya mewakili Ethernet LAN, termasuk simple star dan extended star.

### 6.2.5 Half and Full Duplex Communication

Duplex menyatakan **arah transmisi data** antara dua perangkat.

| Mode | Penjelasan | Contoh |
|---|---|---|
| **Half-duplex** | Kedua perangkat bisa mengirim dan menerima, tetapi **tidak bersamaan**. Hanya satu perangkat yang boleh mengirim atau menerima pada satu waktu di shared medium | **WLAN** dan legacy bus topology dengan **Ethernet hub** |
| **Full-duplex** | Kedua perangkat bisa mengirim dan menerima **bersamaan**. Data link layer menganggap media selalu tersedia untuk kedua node | **Ethernet switch** (default full-duplex, tetapi bisa half-duplex kalau terhubung ke Ethernet hub) |

Ringkasnya, half-duplex membatasi pertukaran data ke satu arah pada satu waktu, sedangkan full-duplex mengirim dan menerima secara bersamaan.

Dua interface yang terhubung, misalnya NIC host dan port Ethernet switch, **harus memakai duplex mode yang sama**. Kalau tidak, terjadi **duplex mismatch** yang menimbulkan inefisiensi dan latency pada link.

### 6.2.6 Access Control Methods

**Multiaccess network** adalah jaringan yang bisa berisi dua atau lebih end device yang mencoba mengakses jaringan secara bersamaan. Contohnya Ethernet LAN dan WLAN.

Ada dua access control method dasar untuk shared media:

| Metode | Cara kerja | Contoh |
|---|---|---|
| **Contention-based access** | Semua node bekerja **half-duplex** dan **berebut** memakai media. Hanya satu perangkat yang bisa mengirim pada satu waktu, jadi ada proses khusus kalau lebih dari satu perangkat mengirim bersamaan | **CSMA/CD** pada legacy bus-topology Ethernet LAN. **CSMA/CA** pada Wireless LAN |
| **Controlled access** | Setiap node punya **giliran** sendiri untuk memakai media. Jaringan legacy jenis **deterministic** ini tidak efisien karena perangkat harus menunggu gilirannya | Legacy **Token Ring**, legacy **ARCNET** |

> Catatan: Ethernet saat ini bekerja **full-duplex** dan **tidak butuh access method**.

### 6.2.7 Contention-Based Access: CSMA/CD

Contoh contention-based access network:

- Wireless LAN (memakai **CSMA/CA**)
- Legacy bus-topology Ethernet LAN (memakai **CSMA/CD**)
- Legacy Ethernet LAN yang memakai hub (memakai **CSMA/CD**)

Jaringan ini bekerja **half-duplex**, jadi perlu proses yang mengatur kapan perangkat boleh mengirim dan apa yang terjadi kalau beberapa perangkat mengirim bersamaan.

Kalau dua perangkat mengirim bersamaan, terjadi **collision**. Di legacy Ethernet LAN, kedua perangkat akan mendeteksi collision itu. Inilah bagian **collision detection (CD)** dari CSMA/CD. NIC mendeteksinya dengan membandingkan data yang dikirim dengan data yang diterima, atau dengan mengenali **amplitudo sinyal yang lebih tinggi dari normal** di media. Data dari kedua perangkat rusak dan harus **dikirim ulang**.

**Proses CSMA/CD pada legacy Ethernet LAN dengan hub:**

1. **PC1 Sends a Frame.** PC1 punya Ethernet frame untuk PC3. NIC PC1 memeriksa apakah ada perangkat yang sedang mengirim. Kalau tidak mendeteksi **carrier signal**, NIC menganggap jaringan tersedia lalu mengirim frame.
2. **The Hub Receives the Frame.** Ethernet hub disebut juga **multiport repeater**. Bit yang masuk di satu port diregenerasi lalu dikirim ke **semua port lain**. Kalau PC2 ingin mengirim tetapi sedang menerima frame, PC2 harus menunggu sampai channel kosong.
3. **The Hub Sends the Frame.** Semua perangkat yang terhubung ke hub menerima frame. Karena destination data link address-nya milik PC3, hanya PC3 yang menerima dan menyalin seluruh frame. NIC perangkat lain mengabaikannya.

### 6.2.8 Contention-Based Access: CSMA/CA

**CSMA/CA** (*carrier sense multiple access/collision avoidance*) dipakai oleh **IEEE 802.11 WLAN**.

- Memakai cara yang mirip CSMA/CD untuk mendeteksi apakah media kosong, ditambah teknik lain.
- Di lingkungan wireless, perangkat **mungkin tidak bisa mendeteksi collision**. Jadi CSMA/CA **tidak mendeteksi** collision, melainkan **berusaha menghindarinya** dengan **menunggu sebelum mengirim**.
- Setiap perangkat yang mengirim menyertakan **durasi waktu** yang dibutuhkan untuk transmisinya. Perangkat wireless lain menerima informasi ini dan tahu berapa lama media tidak tersedia.
- Contoh gambar: host A sedang menerima frame dari access point. Host B dan C juga melihat frame itu dan tahu berapa lama channel tidak bisa dipakai, jadi mereka tidak mengirim.
- Setelah perangkat wireless mengirim **802.11 frame**, penerima membalas dengan **acknowledgment** agar pengirim tahu frame sudah sampai.

Baik Ethernet LAN dengan hub maupun WLAN, sistem contention-based **tidak scale dengan baik** saat media dipakai berat.

> Catatan: Ethernet LAN yang memakai **switch tidak memakai sistem contention-based**, karena switch dan NIC host bekerja dalam mode **full-duplex**.

**Tambahan: perbandingan singkat**

| | CSMA/CD | CSMA/CA |
|---|---|---|
| Dipakai di | Legacy Ethernet (bus, hub) | WLAN IEEE 802.11 |
| Terhadap collision | **Mendeteksi** lalu kirim ulang | **Menghindari** dengan menunggu |
| Acknowledgment | Tidak disebut di materi | Penerima mengirim acknowledgment |

### 6.2.9 Check Your Understanding: Topologies

Instruksi: 5 soal, nilai minimal 70% untuk lulus, percobaan tidak terbatas, tanpa batas waktu.

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which topology displays networking device layer IP addresses? | **Logical topology** | Logical topology memakai Layer 3 IP addressing scheme |
| 2 | What kind of network would use point-to-point, hub and spoke, or mesh topologies? | **WAN** | Ketiganya adalah physical WAN topology |
| 3 | Which LAN topology is a hybrid topology? | **Extended star** | Gabungan beberapa star yang saling terhubung |
| 4 | Which duplex communication method is used in WLANs? | **Half-duplex** | WLAN adalah shared medium |
| 5 | Which media access control method is used in legacy Ethernet LANs? | **Carrier sense multiple access/collision detection** | CSMA/CD |

Nilai yang terekam: **80%** (lulus). Selama mengerjakan, beberapa jawaban sempat salah lalu diubah: soal 2 (PAN, lalu WLAN, lalu WAN), soal 3 (Ring), dan soal 4 (Full-duplex). OCR tidak merekam soal mana yang salah pada nilai akhir.

---

## 6.3 Data Link Frame

### 6.3.1 The Frame

Data link layer menyiapkan data yang ter-*encapsulate* (biasanya IPv4 atau IPv6 packet) untuk diangkut lewat media lokal dengan membungkusnya memakai **header** dan **trailer** sehingga menjadi **frame**. Informasi yang ditambahkan ke frame ditentukan oleh protokol yang dipakai.

Data link protocol bertanggung jawab atas komunikasi **NIC-to-NIC dalam jaringan yang sama**. Setiap jenis frame punya tiga bagian dasar:

1. **Header**
2. **Data**
3. **Trailer**

- Berbeda dengan protokol encapsulation lain, data link layer menambahkan informasi berupa **trailer di akhir frame**.
- Semua data link protocol menaruh data di **data field** frame. Tetapi struktur frame serta field di header dan trailer **berbeda-beda sesuai protokol**.
- **Tidak ada satu struktur frame** yang cocok untuk semua jenis media. Jumlah control information di frame menyesuaikan access control requirement media dan logical topology.
- Contoh: frame WLAN harus memuat prosedur **collision avoidance**, jadi butuh control information tambahan dibanding Ethernet frame.
- Di lingkungan yang rentan gangguan (*fragile environment*), dibutuhkan lebih banyak kontrol agar data sampai. Field header dan trailer menjadi lebih besar. Artinya **overhead lebih tinggi** dan **transmission rate lebih lambat**.

### 6.3.2 Frame Fields

**Framing** memecah aliran data menjadi kelompok yang bisa diuraikan, dengan control information di header dan trailer sebagai nilai di field yang berbeda. Format ini memberi struktur pada sinyal fisik sehingga bisa dikenali node dan di-decode menjadi packet di tujuan.

Generic frame fields:

```
|<-------------- Header -------------->|<-- Data -->|<------ Trailer ------>|
| Frame Start | Addressing | Type | Control | Packet (Data) | Error Detection | Frame Stop |
```

Tidak semua protokol memakai semua field ini. Format frame yang sebenarnya ditentukan oleh standar data link protocol masing-masing.

| Field | Fungsi |
|---|---|
| **Frame start and stop indicator flags** | Menandai batas **awal dan akhir** frame |
| **Addressing** | Menunjukkan **source dan destination node** di media |
| **Type** | Mengidentifikasi **Layer 3 protocol** di data field |
| **Control** | Mengidentifikasi layanan flow control khusus seperti **QoS** (*quality of service*). QoS memberi prioritas forwarding untuk jenis pesan tertentu, misalnya frame **VoIP** (*voice over IP*) karena sensitif terhadap delay |
| **Data** | Berisi **frame payload** (packet header, segment header, dan data) |
| **Error Detection** | Ditaruh setelah data dan membentuk **trailer** |

**Error detection**

- Data link protocol menambahkan trailer di akhir setiap frame. Dalam proses **error detection**, trailer menentukan apakah frame tiba tanpa error.
- Trailer berisi **ringkasan logis atau matematis** dari bit-bit yang menyusun frame.
- Error detection dibutuhkan karena sinyal di media bisa terkena interference, distortion, atau loss yang mengubah nilai bit secara signifikan.
- Node pengirim membuat ringkasan logis isi frame yang disebut nilai **CRC** (*cyclic redundancy check*). Nilai ini ditaruh di field **FCS** (*frame check sequence*).
- Di **Ethernet trailer**, FCS memberi cara bagi node penerima untuk menentukan apakah frame mengalami **transmission error**.

### 6.3.3 Layer 2 Addresses

- Data link layer menyediakan addressing untuk mengangkut frame di shared local media. Alamat di layer ini disebut **physical address**.
- Addressing data link ada di **frame header** dan menunjukkan **destination node di jaringan lokal**.
- Alamat ini biasanya ada di **awal frame**, supaya NIC bisa cepat memeriksa apakah alamatnya cocok dengan Layer 2 address miliknya sebelum menerima sisa frame. Header juga bisa berisi **source address**.

| | **Layer 2 (physical address)** | **Layer 3 (logical address)** |
|---|---|---|
| Struktur | **Tidak hierarkis**, unik untuk perangkat tertentu | **Hierarkis** |
| Menunjukkan lokasi jaringan? | **Tidak** | Ya |
| Kalau perangkat pindah jaringan | Alamat tetap sama | Berubah sesuai jaringan baru |
| Jangkauan | Hanya **local delivery**, tidak berarti di luar jaringan lokal | Dibawa dari source host sampai destination host, berapa pun jumlah hop-nya |

Layer 2 address hanya dipakai untuk menghubungkan perangkat di **shared media yang sama, dalam IP network yang sama**.

**Contoh pada gambar:** Original Source `192.168.1.110` mengirim ke Final Destination Web Server `172.16.1.99`. Di setiap titik, IP packet dibungkus ke **data link frame baru**. Setiap frame berisi source data link address dari NIC yang mengirim dan destination data link address dari NIC yang menerima.

| Hop | L2 Source NIC | L2 Destination NIC | L3 Source IP | L3 Destination IP |
|---|---|---|---|---|
| **Host-to-Router** | Host | R1 | 192.168.1.110 | 172.16.1.99 |
| **Router-to-Router** | R1 | R2 | 192.168.1.110 | 172.16.1.99 |
| **Router-to-Host** | R2 | Server | 192.168.1.110 | 172.16.1.99 |

Alamat Layer 2 berganti di setiap hop, sedangkan alamat Layer 3 tetap.

Kalau data harus pindah ke network segment lain, dibutuhkan intermediary device seperti **router**. Router:

1. Menerima frame berdasarkan **physical address**.
2. Membuka frame untuk memeriksa **hierarchical address** (IP address).
3. Memakai IP address untuk menentukan lokasi jaringan tujuan dan **best path**.
4. Membuat **frame baru** untuk packet itu, lalu mengirimnya ke segmen berikutnya menuju tujuan akhir.

### 6.3.4 LAN and WAN Frames

- **Ethernet** dipakai oleh wired LAN. Komunikasi wireless memakai protokol **WLAN (IEEE 802.11)**. Keduanya dirancang untuk **multiaccess networks**.
- WAN dulu memakai protokol lain untuk topologi point-to-point, hub-spoke, dan full-mesh, antara lain:
  - **PPP** (*Point-to-Point Protocol*)
  - **HDLC** (*High-Level Data Link Control*)
  - **Frame Relay**
  - **ATM** (*Asynchronous Transfer Mode*)
  - **X.25**
- Protokol Layer 2 WAN ini sekarang **mulai digantikan oleh Ethernet**.

Di jaringan TCP/IP, **semua protokol OSI Layer 2 bekerja dengan IP di OSI Layer 3**. Namun protokol Layer 2 yang dipakai bergantung pada **logical topology** dan **physical media**.

- Setiap protokol menjalankan media access control untuk Layer 2 logical topology tertentu. Perangkat yang bertindak sebagai node di data link layer antara lain **NIC komputer**, **interface router**, dan **Layer 2 switch**.
- Protokol Layer 2 untuk sebuah topologi ditentukan oleh **teknologi** yang dipakai untuk membangun topologi itu. Teknologinya ditentukan oleh **ukuran jaringan** (jumlah host dan cakupan geografis) dan **layanan** yang disediakan.

| | LAN | WAN |
|---|---|---|
| Cakupan | Kecil (satu gedung atau kampus multi-gedung) | Luas (kota atau beberapa kota) |
| Bandwidth | Tinggi, mendukung banyak host | Biasanya lebih rendah karena biaya link jarak jauh |
| Alasan | Wilayah kecil dan kepadatan pengguna tinggi membuat teknologi bandwidth tinggi **cost-effective** | Teknologi bandwidth tinggi biasanya **tidak cost-effective** untuk jarak jauh |

Perbedaan bandwidth ini membuat LAN dan WAN biasanya memakai protokol berbeda.

**Data link layer protocols:** Ethernet, 802.11 Wireless, PPP, HDLC, dan Frame Relay. Animasi contoh menunjukkan **Ethernet Frame** di LAN dan **PPP Frame** di link serial antar router.

### Kuis 6.3 (Check Your Understanding)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What does the data link layer add to a Layer 3 packet to create a frame? (Choose two.) | **Header** dan **Trailer** | |
| 2 | What is the function of the last field in a data link layer frame? | **To determine whether the frame experienced transmission errors** | Field terakhir adalah error detection (FCS) di trailer |
| 3 | Which lists the Layer 2 and Layer 3 address fields in the correct order? | **Destination NIC address, source NIC address, source IP address, destination IP address** | Urutan pada gambar 6.1.1 dan 6.3.3 |
| 4 | Which of the following are data link layer protocols? (Choose three) | **802.11**, **PPP**, **Ethernet** | UDP adalah protokol transport layer |

Nilai yang terekam: **100%**.

Catatan untuk soal 4: satu opsi terbaca "pe" di OCR, mungkin IP. Opsi itu bukan jawaban.

---

## 6.4 Module Practice and Quiz

### 6.4.1 What did I learn in this module?

**Purpose of the Data Link Layer**

- Data link layer (Layer 2) menyiapkan network data untuk physical network dan bertanggung jawab atas komunikasi NIC-to-NIC.
- Tanpa data link layer, IP harus menyesuaikan diri dengan setiap jenis media di jalur pengiriman.
- IEEE 802 LAN/MAN data link layer terdiri dari sublayer **LLC** dan **MAC**. MAC menyediakan data encapsulation lewat **frame delimiting, addressing, dan error detection**.
- Router interface membungkus packet ke frame yang sesuai, dan setiap link diakses dengan media access control method yang cocok.
- Organisasi standar network access layer: **IEEE, ITU, ISO, ANSI**.

**Topologies**

- Dua jenis topologi: **physical** dan **logical**. Data link layer "melihat" logical topology, yang memengaruhi framing dan media access control.
- Physical WAN topology: **point-to-point, hub and spoke, mesh**. Penambahan koneksi fisik perantara tidak selalu mengubah logical topology.
- Physical LAN topology: **star, extended star, bus, ring**.
- Half-duplex satu arah pada satu waktu, full-duplex bersamaan. Interface yang terhubung harus memakai duplex mode yang sama agar tidak terjadi **duplex mismatch**.
- Access control method untuk shared media: **contention-based** dan **controlled**. Contoh contention-based: **CSMA/CD** untuk bus-topology Ethernet LAN, **CSMA/CA** untuk WLAN.

**Data Link Frame**

- Frame = **header + data + trailer**. Data link layer menambahkan trailer, tidak seperti protokol encapsulation lain.
- Frame fields: frame start and stop indicator flags, addressing, type, control, data, error detection.
- Alamat Layer 2 adalah **physical address** di frame header, hanya untuk **local delivery**.
- Protokol Layer 2 bergantung pada logical topology dan physical media. Contoh: Ethernet, 802.11 Wireless, PPP, HDLC, Frame Relay.

### Kunci Jawaban Module Quiz

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What identifier is used at the data link layer to uniquely identify an Ethernet device? | **MAC address** | Physical address Layer 2 |
| 2 | What attribute of a NIC would place it at the data link layer of the OSI model? | **MAC address** | RJ-45 port dan kabel adalah physical layer, IP address adalah network layer |
| 3 | Which two engineering organizations define open standards and protocols that apply to the data link layer? (Choose two.) | **International Telecommunication Union (ITU)** dan **Institute of Electrical and Electronics Engineers (IEEE)** | IANA, ISOC, dan EIA tidak ada di daftar 6.1.4 |
| 4 | What is true concerning physical and logical topologies? | **Logical topologies refer to how a network transfers data between devices.** | Physical topology tidak menampilkan IP addressing, dan logical topology tidak selalu sama dengan physical |
| 5 | What method is used to manage contention-based access on a wireless network? | **CSMA/CA** | |
| 6 | A technician has been asked to develop a physical topology for a network that provides a high level of redundancy. Which physical topology requires that every node is attached to every other node on the network? | **Mesh** | Setiap node terhubung ke semua node lain |
| 7 | Which statement describes the half-duplex mode of data transmission? | **Data that is transmitted over the network flows in one direction at a time.** | "Hanya satu arah" saja adalah simplex. "Dua arah bersamaan" adalah full-duplex |
| 8 | Which is a function of the Logical Link Control (LLC) sublayer? | **To identify which network layer protocol is being used** | Addressing dan media access adalah tugas MAC |
| 9 | Which data link layer media access control method does Ethernet use with legacy Ethernet hubs? | **CSMA/CD** | |
| 10 | What are the two sublayers of the OSI model data link layer? (Choose two.) | **LLC** dan **MAC** | |
| 11 | Which layer of the OSI model is responsible for specifying the encapsulation method used for specific types of media? | **Data link** | |
| 12 | What type of physical topology can be created by connecting all Ethernet cables to a central device? | **Star** | |
| 13 | What are two services performed by the data link layer of the OSI model? (Choose two.) | **It accepts Layer 3 packets and encapsulates them into frames.** dan **It provides media access control and performs error detection.** | Menentukan path adalah Layer 3. MAC address table dibangun oleh switch, bukan layanan data link layer secara umum |
| 14 | Although CSMA/CD is still a feature of Ethernet, why is it no longer necessary? | **The use of full-duplex capable Layer 2 switches** | Full-duplex tidak butuh access control |

Nilai yang terekam: **71%** (10 dari 14 benar, lulus tipis di atas batas 70%). OCR tidak merekam soal mana yang salah. Pada soal 6, opsi **Star** sempat terekam terpilih sebelum berpindah, jadi soal itu mungkin salah satunya.

---

## Poin Kunci untuk Ujian

1. Data link layer = **Layer 2**, komunikasi **NIC-to-NIC**, membungkus **packet menjadi frame**, dan menolak frame yang rusak.
2. Dua sublayer IEEE 802: **LLC (802.2)** mengidentifikasi network layer protocol, **MAC (802.3, 802.11, 802.15)** menangani encapsulation, addressing, dan media access di hardware.
3. Data encapsulation oleh MAC: **frame delimiting, addressing, error detection**.
4. Fungsi Layer 2 router di setiap hop: **accept, de-encapsulate, re-encapsulate, forward**. Melihat routing table adalah fungsi Layer 3.
5. Standar data link **tidak** dibuat lewat RFC atau oleh IETF. Organisasinya **IEEE, ITU, ISO, ANSI**.
6. **Physical topology** = koneksi fisik dan lokasi. **Logical topology** = cara frame berpindah, menampilkan interface dan IP address. Data link layer melihat logical topology.
7. WAN: **point-to-point** (paling sederhana dan umum), **hub and spoke** (branch lewat central site), **mesh** (semua terhubung, high availability, mahal). **Partial mesh** = hybrid.
8. LAN: **star**, **extended star** (hybrid), legacy **bus** (perlu terminasi, coax) dan **ring** (FDDI, Token Ring).
9. **Half-duplex**: WLAN dan hub. **Full-duplex**: switch (default). Duplex berbeda di dua ujung = **duplex mismatch**.
10. Access control: **contention-based** (CSMA/CD, CSMA/CA) dan **controlled** (Token Ring, ARCNET, deterministic).
11. **CSMA/CD** mendeteksi collision (legacy Ethernet, hub). **CSMA/CA** menghindari collision dan memakai acknowledgment (WLAN 802.11). Switch full-duplex tidak butuh keduanya.
12. Hub adalah **multiport repeater**: bit diregenerasi dan dikirim ke semua port lain.
13. Frame = **header + data + trailer**. Field: start/stop flags, addressing, type, control (QoS), data, error detection.
14. Trailer berisi **FCS** yang memuat nilai **CRC** untuk mendeteksi transmission error.
15. Alamat Layer 2 (**MAC/physical**) tidak hierarkis, hanya untuk **local delivery**, dan **berganti di setiap hop**. Alamat Layer 3 (**IP**) hierarkis dan tetap dari source sampai destination.
16. Urutan field alamat pada frame: **Destination NIC, Source NIC, Source IP, Destination IP**.
17. Protokol data link: **Ethernet, 802.11, PPP, HDLC, Frame Relay** (juga ATM dan X.25 di WAN lama). UDP dan IP **bukan** protokol data link.
