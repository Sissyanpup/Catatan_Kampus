# Rangkuman Modul 3: Protocols and Models (Cisco ITN)

Sumber: catatan OCR `modul30-32.md`, `modul33-34.md`, `modul35-37.md`, dan `modul38.md` (diambil 25 November 2026). Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Tujuan modul:** menjelaskan cara protokol jaringan memungkinkan perangkat mengakses sumber daya jaringan lokal dan jarak jauh.

| Topik | Tujuan topik |
|---|---|
| 3.1 The Rules | Menjelaskan jenis aturan yang diperlukan agar komunikasi berhasil |
| 3.2 Protocols | Menjelaskan alasan protokol diperlukan dalam komunikasi jaringan |
| 3.3 Protocol Suites | Menjelaskan tujuan mematuhi suatu *protocol suite* |
| 3.4 Standards Organizations | Menjelaskan peran organisasi standar bagi interoperabilitas jaringan |
| 3.5 Reference Models | Menjelaskan peran model TCP/IP dan OSI dalam standardisasi komunikasi |
| 3.6 Data Encapsulation | Menjelaskan cara enkapsulasi memungkinkan data dikirim lewat jaringan |
| 3.7 Data Access | Menjelaskan cara host lokal mengakses sumber daya di jaringan |

---

## 3.0 Pendahuluan

- **Protokol** adalah sekumpulan aturan yang disepakati dan dibuat oleh organisasi standar.
- **Model** membantu memvisualisasikan aturan itu dan letaknya dalam jaringan.
- Aktivitas 3.0.3 *Design a Communications System*: merancang cara berkomunikasi dengan mekanik bengkel yang berbicara dalam bahasa lain.

---

## 3.1 Aturan Komunikasi

### 3.1.2 Dasar komunikasi

Koneksi fisik saja tidak cukup. Perangkat harus tahu **cara** berkomunikasi. Semua metode komunikasi punya tiga unsur:

| Unsur | Arti |
|---|---|
| **Source** (pengirim) | Orang atau perangkat yang mengirim pesan |
| **Destination** (penerima) | Pihak yang menerima dan menafsirkan pesan |
| **Channel** (saluran) | Media yang menjadi jalur pesan dari sumber ke tujuan |

### 3.1.3 dan 3.1.4 Protokol dan pembentukan aturan

Protokol bergantung pada metode komunikasinya: aturan menelepon berbeda dari aturan mengirim surat. Sebelum berkomunikasi, kedua pihak harus menyepakati caranya dan memformat pesan agar bisa dipahami.

Protokol harus mencakup:

1. Pengirim dan penerima yang teridentifikasi.
2. Bahasa dan tata bahasa yang sama.
3. Kecepatan dan waktu pengiriman.
4. Persyaratan konfirmasi (*acknowledgment*).

### 3.1.5 Persyaratan protokol jaringan

| Persyaratan | Inti |
|---|---|
| **Message encoding** | Mengubah informasi ke bentuk yang bisa dikirim |
| **Message formatting and encapsulation** | Memberi struktur pada pesan dan membungkusnya |
| **Message size** | Membatasi ukuran potongan pesan |
| **Message timing** | Mengatur kecepatan, batas waktu tunggu, dan giliran mengirim |
| **Message delivery options** | Menentukan siapa penerimanya |

### 3.1.6 Encoding

- **Encoding**: mengubah informasi menjadi bentuk lain yang sesuai untuk dikirim.
- **Decoding**: kebalikannya, yaitu menafsirkan kembali informasi di penerima.
- Host pengirim mengubah pesan menjadi **bit**, lalu bit dikodekan sesuai medianya:

| Media | Bentuk sinyal |
|---|---|
| Kabel tembaga | Pola tegangan listrik |
| Fiber optik | Cahaya inframerah |
| Nirkabel | Gelombang mikro |

Alurnya: Source → Encoder → Transmitter → Transmission medium (channel) → Receiver → Decoder → Destination.

### 3.1.7 Formatting dan encapsulation

- Pesan harus memakai format tertentu. Formatnya bergantung pada jenis pesan dan salurannya.
- Analogi: surat (pesan) dimasukkan ke amplop yang memuat alamat pengirim dan penerima. Jika alamat atau formatnya salah, surat tidak sampai.
- **Encapsulation**: menempatkan satu format pesan di dalam format pesan lain.
- **De-encapsulation**: kebalikannya, yaitu penerima mengeluarkan surat dari amplop.
- **IP** (Internet Protocol) berfungsi seperti amplop. IP mengirim pesan dari sumber ke tujuan lewat satu jaringan atau lebih. Header IPv6 berukuran 40 byte dan memuat alamat sumber serta tujuan.

### 3.1.8 Message size

- Pesan panjang dipecah menjadi **frame** yang memenuhi ukuran minimum dan maksimum. Frame yang terlalu panjang atau terlalu pendek tidak dikirimkan.
- Batas ukuran bisa berbeda, tergantung salurannya.
- Tiap frame membawa potongan pesan dan informasi alamatnya sendiri. Host penerima menyusun ulang potongan itu menjadi pesan asli.

### 3.1.9 Message timing

| Komponen | Arti |
|---|---|
| **Flow control** | Mengatur laju pengiriman: seberapa banyak dan seberapa cepat informasi dikirim |
| **Response timeout** | Menentukan lama menunggu balasan dan tindakan jika waktu habis |
| **Access method** | Menentukan kapan perangkat boleh mengirim. Jika dua pihak mengirim bersamaan, terjadi *collision*. Di WLAN, NIC memeriksa dulu apakah media nirkabel tersedia |

### 3.1.10 Message delivery options

| Cara kirim | Penerima |
|---|---|
| **Unicast** | Satu end device |
| **Multicast** | Satu atau beberapa end device (satu kelompok) |
| **Broadcast** | Semua end device |

> Secara bawaan, switch meneruskan paket multicast ke semua port selain port masuknya. Hanya host anggota kelompok multicast yang memproses paket itu.

### 3.1.11 Ikon node

Dokumen dan topologi jaringan sering menggambarkan perangkat jaringan dan end device sebagai **node**, biasanya berbentuk lingkaran.

---

## 3.2 Protokol

### 3.2.1 Jenis protokol jaringan

Protokol jaringan menetapkan format dan aturan bersama untuk bertukar pesan. Protokol diterapkan oleh end device dan perangkat perantara, lewat perangkat lunak, perangkat keras, atau keduanya.

| Jenis | Fungsi | Contoh |
|---|---|---|
| **Network communications** | Memungkinkan dua perangkat atau lebih berkomunikasi lewat satu jaringan atau lebih | IP, TCP, HTTP |
| **Network security** | Mengamankan data: autentikasi, integritas, dan enkripsi | SSH, SSL, TLS |
| **Routing** | Memungkinkan router bertukar informasi rute, membandingkan jalur, dan memilih yang terbaik | OSPF, BGP |
| **Service discovery** | Mendeteksi perangkat atau layanan secara otomatis | DHCP, DNS |

### 3.2.2 Fungsi protokol jaringan

| Fungsi | Penjelasan | Contoh |
|---|---|---|
| **Addressing** | Mengidentifikasi pengirim dan penerima | Ethernet, IPv4, IPv6 |
| **Reliability** | Menjamin pengiriman jika pesan hilang atau rusak | TCP |
| **Flow control** | Menjaga data mengalir pada laju yang efisien | TCP |
| **Sequencing** | Memberi label unik pada tiap segment agar bisa disusun ulang, termasuk saat hilang, terlambat, atau tidak urut | TCP |
| **Error detection** | Mengetahui apakah data rusak selama pengiriman | Ethernet, IPv4, IPv6, TCP |
| **Application interface** | Komunikasi antarproses pada aplikasi jaringan | HTTP, HTTPS |

### 3.2.3 Interaksi protokol

Contoh saat perangkat meminta halaman web:

| Protokol | Tugas |
|---|---|
| **HTTP** | Mengatur interaksi web server dan web client, termasuk isi dan format permintaan serta balasan |
| **TCP** | Mengelola tiap percakapan, menjamin pengiriman yang andal, dan mengatur flow control |
| **IP** | Mengirim pesan dari pengirim ke penerima. Dipakai router untuk meneruskan pesan lintas jaringan |
| **Ethernet** | Mengirim pesan dari satu NIC ke NIC lain pada Ethernet LAN yang sama |

---

## 3.3 Protocol Suite

### 3.3.1 Pengertian

- **Protocol suite**: sekelompok protokol yang saling berkaitan dan diperlukan untuk menjalankan fungsi komunikasi.
- **Protocol stack**: gambaran protokol dalam bentuk lapisan. Layanan lapisan atas bergantung pada fungsi lapisan di bawahnya.
- Lapisan bawah memindahkan data dan melayani lapisan atas. Lapisan atas berfokus pada isi pesan.

Analogi percakapan tatap muka:

| Lapisan | Isi |
|---|---|
| Content layer | Isi percakapan yang diucapkan |
| Rules layer | Pakai bahasa yang sama, tunggu giliran, beri tanda jika selesai |
| Physical layer | Suara yang keluar dari mulut |

### 3.3.2 Perkembangan protocol suite

| Suite | Keterangan |
|---|---|
| **TCP/IP** (Internet Protocol Suite) | Paling umum saat ini. Standar terbuka yang dikelola IETF |
| **OSI** | Dikembangkan bersama oleh ISO dan ITU pada 1977. Kini dikenal terutama karena model tujuh lapisannya, sedangkan protokolnya sebagian besar digantikan TCP/IP |
| **AppleTalk** | Milik Apple, 1985. Digantikan TCP/IP pada 1995 |
| **Novell NetWare** | Milik Novell, 1983, memakai IPX. Digantikan TCP/IP pada 1995 |

### 3.3.3 Contoh protokol TCP/IP

Protokol TCP/IP tersedia di lapisan application, transport, dan internet. **Lapisan network access tidak punya protokol TCP/IP**. Lapisan itu memakai protokol seperti Ethernet dan WLAN untuk mengirim paket IP lewat media fisik.

| Lapisan | Contoh pada permintaan web |
|---|---|
| Application | HTTP |
| Transport | TCP |
| Internet | IP |
| Network Access | Ethernet (bisa juga WLAN atau seluler) |

### 3.3.4 Daftar protokol TCP/IP

TCP/IP bersifat:

- **Open standard**: tersedia bebas bagi publik dan boleh dipakai vendor mana pun.
- **Standards-based**: didukung industri dan disetujui organisasi standar, sehingga produk dari pabrikan berbeda bisa bekerja sama.

**Application layer**

| Kelompok | Protokol | Fungsi |
|---|---|---|
| Name system | DNS | Menerjemahkan nama domain menjadi IP address |
| Host config | DHCPv4 | Memberi alamat IPv4 otomatis saat *start-up*. Alamat bisa dipakai ulang |
| | DHCPv6 | Memberi alamat IPv6 otomatis saat *start-up* |
| | SLAAC | Perangkat memperoleh informasi alamat IPv6 tanpa server DHCPv6 |
| Email | SMTP | Mengirim email dari client ke server dan antarserver |
| | POP3 | Mengambil email dari server dan mengunduhnya ke aplikasi lokal |
| | IMAP | Mengakses email yang tetap tersimpan di server |
| File transfer | FTP | Transfer berkas yang andal, *connection-oriented*, dan ada konfirmasi |
| | SFTP | Transfer berkas terenkripsi, perluasan dari SSH |
| | TFTP | Transfer berkas sederhana, *connectionless*, tanpa konfirmasi, *overhead* lebih kecil dari FTP |
| Web | HTTP | Pertukaran teks, gambar, suara, dan video di web |
| | HTTPS | HTTP yang terenkripsi |
| | REST | Layanan web yang memakai API dan permintaan HTTP untuk membuat aplikasi web |

**Transport layer**

| Protokol | Sifat | Fungsi |
|---|---|---|
| TCP | *Connection-oriented* | Pengiriman andal dengan konfirmasi |
| UDP | *Connectionless* | Mengirim paket antarproses tanpa konfirmasi |

**Internet layer**

| Kelompok | Protokol | Fungsi |
|---|---|---|
| Internet protocol | IPv4 | Mengemas segment menjadi paket dan memberi alamat. Alamat 32 bit |
| | IPv6 | Mirip IPv4 dengan alamat 128 bit |
| | NAT | Menerjemahkan alamat IPv4 privat menjadi alamat IPv4 publik |
| Messaging | ICMPv4 | Memberi umpan balik dari tujuan ke sumber tentang galat pengiriman paket |
| | ICMPv6 | Seperti ICMPv4, untuk IPv6 |
| | ICMPv6 ND | Neighbor Discovery: empat pesan untuk resolusi alamat dan deteksi alamat ganda |
| Routing | OSPF | Link-state, hierarkis berbasis area, standar terbuka, *interior* |
| | EIGRP | Dikembangkan Cisco, metrik gabungan: bandwidth, delay, load, reliability |
| | BGP | *Exterior gateway*, dipakai antar-ISP dan antara ISP dengan pelanggan besar |

**Network access layer**

| Kelompok | Protokol | Fungsi |
|---|---|---|
| Address resolution | ARP | Memetakan alamat IPv4 ke alamat perangkat keras (MAC) |
| Data link | Ethernet | Aturan pengabelan dan persinyalan |
| | WLAN | Aturan sinyal nirkabel di 2,4 GHz dan 5 GHz |

> Dokumentasi lain kadang menempatkan ARP di internet layer (OSI Layer 3). Kursus ini menempatkannya di **network access layer** (OSI Layer 2), karena tujuannya menemukan MAC address.

### 3.3.5 Proses komunikasi TCP/IP

**Web server mengirim (encapsulation):** data → TCP segment → IP packet → Ethernet frame → bit di media.

**Web client menerima (de-encapsulation):** bit → Ethernet frame → IP packet → TCP segment → data yang ditampilkan peramban.

---

## 3.4 Organisasi Standar

### 3.4.1 Standar terbuka

- Mendorong **interoperabilitas, kompetisi, dan inovasi**, serta mencegah satu perusahaan memonopoli pasar.
- Contoh: router nirkabel dari berbagai vendor sama-sama memakai IPv4, IPv6, DHCP, SLAAC, Ethernet, dan 802.11. Client Apple OS X bisa membuka halaman dari server Linux.
- Organisasi standar biasanya **vendor-neutral** dan nirlaba.
- Standar bisa disusun dari nol atau berdasarkan protokol *proprietary*, biasanya dengan melibatkan vendor pembuatnya.

### 3.4.2 Standar internet

| Organisasi | Tanggung jawab |
|---|---|
| **ISOC** (Internet Society) | Mempromosikan pengembangan dan pemakaian internet secara terbuka di seluruh dunia |
| **IAB** (Internet Architecture Board) | Mengelola dan mengembangkan standar internet secara keseluruhan |
| **IETF** (Internet Engineering Task Force) | Mengembangkan dan memelihara teknologi internet dan TCP/IP, termasuk dokumen **RFC** (Request for Comments) |
| **IRTF** (Internet Research Task Force) | Riset jangka panjang, misalnya ASRG, CFRG, P2PRG |
| **ICANN** | Mengoordinasikan alokasi IP address, nama domain, dan informasi lain untuk TCP/IP. Berbasis di Amerika Serikat |
| **IANA** | Mengawasi dan mengelola alokasi IP address, nama domain, dan pengenal protokol untuk ICANN |

Susunan: ISOC → IAB → IETF (diarahkan IESG, berisi *working group*) dan IRTF (diarahkan IRSG, berisi *research group*).

### 3.4.3 Standar elektronik dan komunikasi

| Organisasi | Bidang |
|---|---|
| **IEEE** ("I-triple-E") | Teknik listrik dan elektronika. Standar penting: **802.3** Ethernet dan **802.11** WLAN |
| **EIA** | Pengabelan listrik, konektor, dan rak 19 inci |
| **TIA** | Peralatan radio, menara seluler, perangkat VoIP, komunikasi satelit |
| **ITU-T** | Kompresi video, IPTV, dan komunikasi broadband seperti DSL |

Lab 3.4.4 *Research Networking Standards*: (1) meneliti organisasi standar, (2) refleksi pengalaman memakai internet dan jaringan.

---

## 3.5 Model Referensi

### 3.5.1 Manfaat model berlapis

1. Membantu **perancangan protokol**, karena tiap lapisan punya informasi dan antarmuka yang jelas dengan lapisan di atas dan bawahnya.
2. Mendorong **kompetisi**, karena produk vendor berbeda bisa bekerja sama.
3. Mencegah perubahan teknologi di satu lapisan **memengaruhi lapisan lain**.
4. Menyediakan **bahasa bersama** untuk menjelaskan fungsi jaringan.

> Model hanya representasi cara kerja jaringan, bukan jaringan itu sendiri.

### 3.5.2 Model OSI

Model OSI menjelaskan **apa** yang harus dilakukan di tiap lapisan, tanpa mengatur **bagaimana** caranya.

| Lapisan | Fungsi |
|---|---|
| **7 Application** | Protokol untuk komunikasi antarproses |
| **6 Presentation** | Representasi data yang sama bagi layanan application layer |
| **5 Session** | Mengatur dialog dan mengelola pertukaran data bagi presentation layer |
| **4 Transport** | Memecah (*segment*), mengirim, dan menyusun ulang data antar-end device |
| **3 Network** | Bertukar potongan data lewat jaringan antar-end device yang teridentifikasi |
| **2 Data Link** | Bertukar frame antarperangkat pada media yang sama |
| **1 Physical** | Cara mekanis, elektris, fungsional, dan prosedural untuk mengaktifkan, memelihara, dan menonaktifkan koneksi fisik pengirim bit |

Lapisan OSI lebih sering disebut dengan nomor (Layer 1, Layer 2), sedangkan lapisan TCP/IP hanya dengan nama.

> **Tambahan:** pengingat urutan dari Layer 7 ke 1: *All People Seem To Need Data Processing*.

### 3.5.3 Model TCP/IP

Dibuat awal 1970-an dan disebut juga model internet. Termasuk **protocol model** karena menjelaskan fungsi di tiap lapisan protokol TCP/IP, tetapi juga dipakai sebagai model referensi.

| Lapisan | Fungsi |
|---|---|
| **4 Application** | Menyajikan data kepada pengguna, ditambah encoding dan kendali dialog |
| **3 Transport** | Mendukung komunikasi antarperangkat di jaringan yang beragam |
| **2 Internet** | Menentukan jalur terbaik lewat jaringan |
| **1 Network Access** | Mengendalikan perangkat keras dan media jaringan |

Definisi standar dan protokol TCP/IP dibahas di forum publik dan ditetapkan dalam **RFC** IETF.

### 3.5.4 Perbandingan OSI dan TCP/IP

| OSI | TCP/IP | Contoh protokol |
|---|---|---|
| 7 Application, 6 Presentation, 5 Session | Application | HTTP, DNS, DHCP, FTP |
| 4 Transport | Transport | TCP, UDP |
| 3 Network | Internet | IPv4, IPv6, ICMP |
| 2 Data Link, 1 Physical | Network Access | Ethernet, WLAN, SONET, SDH |

- OSI Layer 3 setara langsung dengan internet layer: pengalamatan dan perutean pesan lewat internetwork.
- OSI Layer 4 setara langsung dengan transport layer: pengiriman yang urut dan andal.
- OSI Layer 5, 6, dan 7 menjadi acuan pengembang aplikasi jaringan.
- TCP/IP tidak menentukan protokol pada media fisik, hanya menjelaskan serah terima dari internet layer. Karena OSI memisahkan data link dan physical, OSI lebih sering dipakai untuk membahas lapisan bawah.

### 3.5.5 Praktik

**Packet Tracer Investigate the TCP/IP and OSI Models in Action**: memakai mode simulasi untuk melihat PDU di tiap lapisan saat PC meminta halaman web.

---

## 3.6 Enkapsulasi Data

### 3.6.1 Segmentasi

Mengirim data besar sebagai satu aliran bit akan membebani jalur. Jika ada link yang putus, seluruh pesan harus dikirim ulang. **Segmentation** memecah aliran data menjadi unit lebih kecil. Paket untuk tujuan yang sama bisa lewat jalur berbeda.

| Manfaat | Penjelasan |
|---|---|
| **Kecepatan** | Data besar dikirim tanpa memonopoli link. Banyak percakapan bisa diselang-seling, disebut **multiplexing** |
| **Efisiensi** | Jika satu segment gagal sampai, hanya segment itu yang dikirim ulang |

### 3.6.2 Sequencing

Segment bisa tiba tidak berurutan, seperti surat 100 halaman dalam 100 amplop. Nomor urut membuat penerima bisa menyusunnya kembali. **TCP** bertanggung jawab atas sequencing.

### 3.6.3 Protocol Data Unit (PDU)

**PDU** adalah bentuk data di suatu lapisan. Saat data turun melalui protocol stack, tiap lapisan menambahkan informasi protokol. Proses ini disebut **encapsulation**.

| Lapisan OSI | Nama PDU | Yang ditambahkan |
|---|---|---|
| Application (5 sampai 7) | **Data** | |
| Transport | **Segment** (TCP) atau **Datagram** (UDP) | Header transport |
| Network | **Packet** | Header network |
| Data Link | **Frame** | Header dan trailer frame |
| Physical | **Bits** | |

> Paket IP kadang disebut juga *IP datagram*.

### 3.6.4 dan 3.6.5 Encapsulation dan de-encapsulation

| | Encapsulation | De-encapsulation |
|---|---|---|
| Terjadi di | Host pengirim | Host penerima |
| Arah | Atas ke bawah | Bawah ke atas |
| Tindakan | Menambah header protokol | Melepas header protokol |
| Contoh | Data → segment → packet → frame → bits | Bits → frame → packet → segment → data |

Informasi dari lapisan atas dianggap data oleh lapisan di bawahnya. Contohnya, TCP segment adalah data di dalam IP packet.

---

## 3.7 Akses Data

### 3.7.1 Alamat

| Aspek | Alamat network layer (Layer 3) | Alamat data link layer (Layer 2) |
|---|---|---|
| Nama | IP address | MAC address (pada Ethernet) |
| Sifat | **Logis** | **Fisik**, tertanam di NIC Ethernet |
| Tugas | Mengirim paket dari sumber asli ke tujuan akhir | Mengirim frame dari NIC ke NIC pada jaringan yang **sama** |
| Panjang | 32 bit (IPv4) atau 128 bit (IPv6) | 12 digit heksadesimal |
| Selama perjalanan | Tetap menunjuk sumber asli dan tujuan akhir | **Berubah di setiap hop** |
| Urutan di header | Source IP, destination IP | **Destination MAC, source MAC** |

Pengalamatan per lapisan:

| Lapisan | Informasi |
|---|---|
| Physical | Bit waktu dan sinkronisasi |
| Data Link | Alamat fisik tujuan dan sumber |
| Network | Alamat logis jaringan tujuan dan sumber |
| Transport | Nomor proses tujuan dan sumber (port) |
| Lapisan atas | Data aplikasi yang dikodekan |

> **Tambahan:** panjang MAC address 48 bit, setara 12 digit heksadesimal.

### 3.7.2 IP address

IP address terdiri atas dua bagian:

| Bagian | IPv4 | IPv6 | Fungsi |
|---|---|---|---|
| Kiri | Network portion | Prefix | Menunjukkan jaringan. Sama untuk semua perangkat di jaringan itu |
| Sisanya | Host portion | Interface ID | Menunjukkan perangkat tertentu. Unik di jaringannya |

Pembatas keduanya ditentukan oleh **subnet mask** (IPv4) atau **prefix-length** (IPv6).

### 3.7.3 dan 3.7.4 Jaringan yang sama

PC1 mengakses FTP server pada jaringan yang sama:

| | Sumber (PC1) | Tujuan (FTP server) |
|---|---|---|
| IP address | 192.168.1.110 | 192.168.1.9 |
| MAC address | AA-AA-AA-AA-AA-AA | CC-CC-CC-CC-CC-CC |

Network portion sama (192.168.1), jadi frame dikirim **langsung** ke penerima. MAC tujuan adalah **MAC perangkat penerima**.

### 3.7.5 sampai 3.7.7 Jaringan berbeda

PC1 mengakses Web Server lewat R1 dan R2:

| | Sumber (PC1) | Tujuan |
|---|---|---|
| IP address | 192.168.1.110 | 172.16.1.99 (**Web Server**) |
| MAC address | AA-AA-AA-AA-AA-AA | 11-11-11-11-11-11 (**R1, default gateway**) |

- Host tujuan tidak bisa dijangkau langsung, jadi frame dikirim ke **default gateway** (router).
- IP tujuan tetap Web Server, sedangkan MAC tujuan adalah MAC interface R1 yang satu jaringan dengan PC1.
- R1 meneruskan paket ke router lain, atau langsung ke server jika jaringannya terhubung ke R1.
- IP default gateway (di sini 192.168.1.1) harus dikonfigurasi di setiap host pada jaringan lokal.

### 3.7.8 Alamat data link di setiap hop

| Tahap | Source IP | Destination IP | Alamat data link |
|---|---|---|---|
| Host ke router (PC1 ke R1) | 192.168.1.110 | 172.16.1.99 | NIC PC1 ke NIC R1 |
| Router ke router (R1 ke R2) | 192.168.1.110 | 172.16.1.99 | NIC R1 ke NIC R2 |
| Router ke server (R2 ke Web Server) | 192.168.1.110 | 172.16.1.99 | NIC R2 ke NIC Web Server |

Di setiap hop, router melepas informasi Layer 2 dari frame yang masuk lalu membuat frame baru sebelum mengirimnya. Alamat tujuan data link adalah router berikutnya (*next hop*) atau perangkat tujuan akhir.

### 3.7.9 dan 3.7.10 Praktik

- **Lab 3.7.9 Install Wireshark**: Wireshark adalah penganalisis protokol (*packet sniffer*) untuk pemecahan masalah, analisis, pengembangan, dan pendidikan.
- **Lab 3.7.10 Use Wireshark to View Network Traffic**: menangkap dan menganalisis lalu lintas.

---

## Kunci Jawaban Kuis

Opsi jawaban di NetAcad diacak setiap percobaan, jadi hafalkan isinya, bukan urutannya. OCR tidak merekam kunci untuk semua soal, sehingga jawaban disusun dari materi dan dicocokkan dengan tanda benar/salah yang sempat terekam.

### Kuis 3.1 (The Rules)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | Mengubah informasi ke bentuk yang tepat untuk dikirim | Encoding |
| 2 | Langkah yang mengurus identifikasi alamat pengirim dan penerima | Formatting |
| 3 | Tiga komponen message timing | Flow control, response timeout, access method |
| 4 | Mengirim ke satu atau beberapa end device, tetapi tidak semua | Multicast |

### Kuis 3.2 (Protocols)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | BGP dan OSPF termasuk jenis protokol apa | Routing |
| 2 | Dua protokol service discovery | DNS dan DHCP |
| 3 | Tujuan sequencing | Memberi label unik pada segment agar bisa disusun ulang dengan benar |
| 4 | Protokol yang menjamin pengiriman andal | TCP |

### Kuis 3.3 (Protocol Suites)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | Lapisan UDP dan TCP | Transport |
| 2 | Dua protokol application layer | DNS dan DHCP |
| 3 | Protokol di network access layer | Ethernet |
| 4 | Dua protokol umpan balik galat pengiriman paket | ICMPv4 dan ICMPv6 |
| 5 | Yang diproses setelah informasi Ethernet dilepas | IP at the internet layer |
| 6 | Tiga layanan internet layer | Internet Protocol, Messaging, Routing Protocols |

### Kuis 3.4 (Standards Organizations)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | Organisasi standar biasanya vendor-neutral | True |
| 2 | Organisasi yang mengurus dokumen RFC | IETF |
| 3 | Organisasi alokasi IP address dan nama domain | IANA |
| 4 | Standar yang dikembangkan EIA | Electric wiring and connectors |

### Kuis 3.6 (Data Encapsulation)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | Memecah aliran data besar sebelum dikirim | Segmentation |
| 2 | PDU transport layer | Segment |
| 3 | Lapisan yang mengenkapsulasi data menjadi frame | Data link |
| 4 | Menambah informasi protokol saat data turun di protocol stack | Encapsulation |

### Kuis 3.7 (Data Access)

| No | Pertanyaan singkat | Jawaban |
|---|---|---|
| 1 | Frame antarperangkat di jaringan IP berbeda harus diteruskan ke default gateway | True |
| 2 | Bagian paling kanan IP address menunjukkan jaringan | False (bagian kiri) |
| 3 | Penentu network portion IPv4 | Subnet mask |
| 4 | Tiga pernyataan benar tentang alamat network dan data link | (a) Network layer 32 atau 128 bit; (b) data link fisik dan network logis; (c) network logis dan data link 12 digit heksadesimal |
| 5 | Urutan dua alamat di frame data link | Destination MAC, source MAC |
| 6 | Alamat data link tidak pernah berubah dari sumber ke tujuan | False (berubah di setiap hop) |

### Module Quiz (15 soal)

| No | Pertanyaan singkat | Jawaban | Alasan |
|---|---|---|---|
| 1 | Tiga singkatan organisasi standar | **IETF, IEEE, IANA** | OSI dan TCP/IP adalah model atau suite, MAC adalah jenis alamat |
| 2 | Mengirim ke semua perangkat di LAN | **Broadcast** | |
| 3 | Tujuan message encoding | **To convert information to the appropriate form for transmission** | Menafsirkan informasi adalah decoding |
| 4 | Semua perangkat menerima pesan yang sama bersamaan | **Broadcast** | Multicast hanya untuk satu kelompok |
| 5 | Dua manfaat model berlapis | **It assists in protocol design** dan **It prevents technology in one layer from affecting other layers** | Model tidak mempercepat paket |
| 6 | Tujuan protokol | **Providing the rules required for a specific type of communication to occur** | |
| 7 | Alamat logis untuk mengirim data ke jaringan jarak jauh | **Destination IP address** | MAC adalah alamat fisik |
| 8 | Istilah umum untuk data di lapisan mana pun | **Protocol data unit** | Segment, packet, dan frame hanya untuk lapisan tertentu |
| 9 | Dua protokol internet layer | **IP dan ICMP** | Opsi lain tidak bekerja di internet layer |
| 10 | Lapisan OSI yang memecah dan menyusun ulang data | **Transport** | |
| 11 | Mengirim ke sekelompok host bersamaan | **Multicast** | |
| 12 | Mengubah data yang diterima menjadi pesan terbaca | **Decoding** | |
| 13 | Yang terjadi pada paket IP sebelum dikirim lewat media fisik | **It is encapsulated in a Layer 2 frame** | Segmentasi terjadi di transport layer |
| 14 | Menempatkan satu pesan di dalam pesan lain | **Encapsulation** | |
| 15 | Urutan protocol stack saat client menyiapkan permintaan web | **HTTP, TCP, IP, Ethernet** | Encapsulation berjalan dari atas ke bawah |

---

## Poin Kunci untuk Ujian

- Tiga unsur komunikasi: source, destination, channel.
- Message timing = flow control, response timeout, access method.
- Unicast = satu, multicast = kelompok, broadcast = semua.
- Routing = OSPF, BGP. Security = SSH, SSL, TLS. Service discovery = DHCP, DNS.
- TCP = andal, flow control, sequencing. UDP = tanpa konfirmasi.
- IETF = RFC. IANA = alokasi IP dan domain untuk ICANN. IEEE = 802.3 dan 802.11. EIA = kabel dan konektor. TIA = radio, seluler, VoIP, satelit. ITU-T = kompresi video, IPTV, DSL.
- OSI = 7 lapisan, TCP/IP = 4 lapisan. Layer 3 = internet, Layer 4 = transport.
- PDU: data → segment → packet → frame → bits.
- Encapsulation turun, de-encapsulation naik.
- IP address = sumber asli ke tujuan akhir. MAC address = NIC ke NIC dan berubah di setiap hop.
- Jaringan sama: MAC tujuan = perangkat tujuan. Jaringan berbeda: MAC tujuan = default gateway.
