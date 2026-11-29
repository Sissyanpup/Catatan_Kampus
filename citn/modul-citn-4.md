# Rangkuman Modul 4: Physical Layer (Cisco ITN)

Sumber: catatan OCR `modul40-42.md`, `modul43.md`, `modul44-45.md`, `modul46.md`, dan `modul47.md` (diambil 29 November 2026). Sebagian OCR berasal dari halaman NetAcad yang diterjemahkan mesin. Di catatan ini istilah teknis dikembalikan ke istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Explain how physical layer protocols, services, and network media support communications across data networks.

| Topic | Topic Objective |
|---|---|
| 4.1 Purpose of the Physical Layer | Menjelaskan tujuan dan fungsi physical layer di jaringan |
| 4.2 Physical Layer Characteristics | Menjelaskan karakteristik physical layer |
| 4.3 Copper Cabling | Mengenali karakteristik dasar copper cabling |
| 4.4 UTP Cabling | Menjelaskan penggunaan kabel UTP di jaringan Ethernet |
| 4.5 Fiber-Optic Cabling | Menjelaskan fiber-optic cabling dan kelebihan utamanya dibanding media lain |
| 4.6 Wireless Media | Menghubungkan perangkat dengan wired dan wireless media |

---

## 4.0 Introduction

- **Physical layer** adalah lapisan paling bawah pada model OSI.
- Pada model TCP/IP, physical layer termasuk bagian dari **Network Access layer**.
- Tanpa physical layer, jaringan tidak ada. Modul ini membahas tiga cara terhubung ke physical layer: **copper**, **fiber-optic**, dan **wireless**.

---

## 4.1 Purpose of the Physical Layer

### 4.1.1 The Physical Connection

Sebelum komunikasi jaringan apa pun bisa terjadi, harus ada **physical connection** ke jaringan lokal, baik untuk mencetak ke printer di rumah maupun membuka website di negara lain.

| Jenis koneksi | Media | Contoh |
|---|---|---|
| **Wired** | Kabel | PC di kantor yang terhubung ke **shared switch** lewat kabel |
| **Wireless** | Radio waves | Laptop, tablet, dan smartphone yang terhubung ke **wireless access point (AP)** atau wireless router |

Komponen sebuah access point (wireless router) pada gambar:

1. **Wireless antennas** (pada versi router di gambar, antena tertanam di dalam).
2. Beberapa **Ethernet switchports**.
3. Satu **internet port**.

Seperti kantor, kebanyakan rumah menyediakan koneksi wired dan wireless ke **LAN** (*local area network*).

**Network Interface Cards (NICs)**

NIC menghubungkan perangkat ke jaringan.

| Jenis NIC | Dipakai untuk | Contoh perangkat |
|---|---|---|
| **Ethernet NIC** | Wired connection | Network printer yang hanya punya Ethernet NIC, jadi harus memakai kabel Ethernet |
| **WLAN NIC** (*wireless local area network*) | Wireless connection | Tablet dan smartphone yang hanya punya WLAN NIC |

Satu end device bisa punya salah satu atau keduanya. Tidak semua physical connection setara dari sisi **performance level**.

### 4.1.2 The Physical Layer

- OSI physical layer menyediakan sarana untuk mengangkut **bits** yang menyusun sebuah **data link layer frame** melintasi network media.
- Layer ini menerima **frame lengkap** dari data link layer, lalu meng-*encode*-nya menjadi rangkaian **signals** yang dikirim ke media lokal.
- Physical layer membuat sinyal **electrical, optical, atau radio wave** yang merepresentasikan bits di setiap frame. Sinyal dikirim ke media **satu per satu** (*one at a time*).
- Bits yang sudah di-encode diterima oleh **end device** atau **intermediate device**.
- Di sisi tujuan, physical layer mengambil setiap sinyal dari media, mengembalikannya ke bentuk bit, lalu meneruskan bits itu **ke data link layer** sebagai frame lengkap.

Animasi encapsulation pada gambar: Web Server membungkus data menjadi **TCP Segment**, lalu **IP Packet**, lalu **Ethernet Frame**, kemudian bits dikirim lewat physical medium ke Web Client.

### Kuis 4.1 (Check Your Understanding)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | True or false? The physical layer is only concerned with wired network connections. | **False** | Physical layer juga menangani wireless (radio wave) |
| 2 | True or false? When a frame is encoded by the physical layer, all bits are sent over the media at the same time. | **False** | Sinyal dikirim one at a time |
| 3 | The physical layer of the receiving device passes bits up to which higher level layer? | **Data link** | Bits diteruskan ke data link layer sebagai frame |
| 4 | What PDU is received by the physical layer for encoding and transmission? | **Frame** | Physical layer menerima frame lengkap dari data link layer |

Nilai yang terekam: **75%** (lulus). OCR tidak merekam soal mana yang salah. Soal 3 muncul dua kali, jadi kemungkinan jawabannya diubah.

---

## 4.2 Physical Layer Characteristics

### 4.2.1 Physical Layer Standards

- Protokol dan operasi pada upper OSI layers dijalankan oleh **software** yang dirancang software engineer dan computer scientist. Layanan dan protokol di TCP/IP suite didefinisikan oleh **IETF** (*Internet Engineering Task Force*).
- Physical layer terdiri dari **electronic circuitry, media, dan connectors** yang dikembangkan oleh engineer. Karena itu standarnya didefinisikan oleh organisasi teknik elektro dan komunikasi.

| | Standar TCP/IP | Standar physical layer |
|---|---|---|
| Diimplementasikan dalam | Software | Hardware |
| Diatur oleh | IETF | Banyak organisasi |

Organisasi yang mendefinisikan dan mengatur standar hardware, media, encoding, dan signaling physical layer:

- **ISO** (*International Organization for Standardization*)
- **TIA/EIA** (*Telecommunications Industry Association/Electronic Industries Association*)
- **ITU** (*International Telecommunication Union*)
- **ANSI** (*American National Standards Institute*)
- **IEEE** (*Institute of Electrical and Electronics Engineers*)
- Otoritas regulator telekomunikasi nasional, termasuk **FCC** (*Federal Communications Commission*) di AS dan **ETSI** (*European Telecommunications Standards Institute*)

Ada juga kelompok standar cabling regional yang membuat spesifikasi lokal: **CSA** (*Canadian Standards Association*), **CENELEC** (*European Committee for Electrotechnical Standardization*), dan **JSA/JIS** (*Japanese Standards Association*).

### 4.2.2 Physical Components

Standar physical layer mencakup tiga area fungsional:

1. **Physical Components**
2. **Encoding**
3. **Signaling**

**Physical components** adalah electronic hardware, media, dan connector yang mengirim sinyal pembawa bits. NIC, interfaces dan connectors, cable materials, serta cable designs semuanya diatur dalam standar physical layer. Port dan interface pada **router Cisco 1941** adalah contoh physical components dengan connector dan **pinout** tertentu sesuai standar.

### 4.2.3 Encoding

**Encoding** atau **line encoding** adalah metode mengubah aliran bit data menjadi "code" yang sudah ditentukan. Code adalah pengelompokan bit yang memberi pola yang bisa diprediksi dan dikenali oleh pengirim maupun penerima. Mirip kode Morse yang memakai titik dan garis.

| Encoding | Dipakai pada |
|---|---|
| **Manchester encoding** | Ethernet 10 Mbps, standar lama seperti **10BASE-T** |
| **4B/5B** | **100BASE-TX** |
| **8B/10B** | **1000BASE-T** |

Manchester encoding:

- Bit **0** = transisi voltage dari **high ke low**.
- Bit **1** = transisi voltage dari **low ke high**.
- Transisi terjadi di **tengah setiap bit period**.

Data rate yang lebih tinggi butuh encoding yang lebih kompleks.

### 4.2.4 Signaling

Physical layer harus menghasilkan sinyal electrical, optical, atau wireless yang merepresentasikan "1" dan "0" di media. Cara bit direpresentasikan disebut **signaling method**. Standar harus menentukan jenis sinyal untuk "1" dan untuk "0". Bisa sesederhana perubahan level sinyal listrik atau optical pulse, misalnya pulse panjang untuk 1 dan pulse pendek untuk 0.

| Media | Bentuk sinyal |
|---|---|
| **Copper cable** | Pola **electrical pulses** |
| **Fiber-optic cable** | Pola **light pulses** |
| **Wireless** | Pola transmisi **microwave** (radio) |

### 4.2.5 Bandwidth

- **Bandwidth** adalah kapasitas suatu media untuk membawa data.
- **Digital bandwidth** mengukur jumlah data yang bisa mengalir dari satu tempat ke tempat lain dalam waktu tertentu.
- Bandwidth **bukan** kecepatan rambat bit. Pada Ethernet 10 Mbps maupun 100 Mbps, bit merambat dengan kecepatan listrik. Bedanya ada pada **jumlah bit yang dikirim per detik**.

Faktor yang menentukan bandwidth praktis sebuah jaringan:

- Sifat physical media.
- Teknologi yang dipilih untuk signaling dan mendeteksi sinyal.

| Unit of Bandwidth | Singkatan | Kesetaraan |
|---|---|---|
| Bits per second | bps | 1 bps = satuan dasar bandwidth |
| Kilobits per second | Kbps | 1 Kbps = 1.000 bps = 10^3 bps |
| Megabits per second | Mbps | 1 Mbps = 1.000.000 bps = 10^6 bps |
| Gigabits per second | Gbps | 1 Gbps = 1.000.000.000 bps = 10^9 bps |
| Terabits per second | Tbps | 1 Tbps = 1.000.000.000.000 bps = 10^12 bps |

### 4.2.6 Bandwidth Terminology

| Istilah | Definisi | Catatan |
|---|---|---|
| **Latency** | Lama waktu, termasuk delay, yang dibutuhkan data untuk berpindah dari satu titik ke titik lain | Di jaringan dengan banyak segmen, kecepatan transfer tidak bisa lebih cepat dari **link paling lambat**. Satu segmen lambat sudah cukup jadi **bottleneck** |
| **Throughput** | Ukuran transfer bits melintasi media dalam periode waktu tertentu | Biasanya **lebih rendah** dari bandwidth |
| **Goodput** | Ukuran data yang **bisa dipakai** (usable data) yang ditransfer dalam periode waktu tertentu | Goodput = throughput dikurangi overhead untuk session establishment, acknowledgments, encapsulation, dan retransmitted bits |

Faktor yang memengaruhi throughput:

- Jumlah traffic.
- Jenis traffic.
- Latency akibat banyaknya network device antara source dan destination.

Urutannya: **goodput < throughput < bandwidth**. Gambar contoh speed test menunjukkan download dan upload speed dalam Mbps.

### Kuis 4.2 (Check Your Understanding)

| No | Pertanyaan | Jawaban |
|---|---|---|
| 1 | Which media uses patterns of microwaves to represent bits? | **Wireless** |
| 2 | Which media uses patterns of light to represent bits? | **Fiber-optic** |
| 3 | Which media uses electrical pulses to represent bits? | **Copper** |
| 4 | Which of these is the name for the capacity of a medium to carry data? | **Bandwidth** |
| 5 | Which of these is a measure of the transfer of bits across the media? | **Throughput** |

Nilai yang terekam: **100%**.

---

## 4.3 Copper Cabling

### 4.3.1 Characteristics of Copper Cabling

Copper cabling adalah jenis kabel paling umum di jaringan saat ini. Ada tiga jenis, masing-masing untuk situasi tertentu.

**Kelebihan:** murah, mudah dipasang, dan **resistance rendah** terhadap arus listrik.
**Keterbatasan:** jarak dan **signal interference**.

Data dikirim lewat kabel tembaga sebagai **electrical pulses**. Detector di network interface perangkat tujuan harus menerima sinyal yang bisa di-decode dengan benar. Makin jauh sinyal merambat, makin turun kualitasnya. Ini disebut **signal attenuation**. Karena itu semua copper media harus mengikuti batas jarak dalam standar.

Timing dan voltage electrical pulses rentan terhadap gangguan dari dua sumber:

| Sumber gangguan | Penjelasan | Penangkal |
|---|---|---|
| **EMI** (*electromagnetic interference*) atau **RFI** (*radio frequency interference*) | Sinyal EMI dan RFI bisa mendistorsi dan merusak sinyal data. Sumbernya antara lain radio waves dan perangkat elektromagnetik seperti lampu fluorescent atau motor listrik | **Metallic shielding** dan **grounding** yang benar |
| **Crosstalk** | Gangguan dari medan listrik atau magnet sinyal pada satu kabel ke sinyal pada kabel di sebelahnya. Arus pada kabel membentuk medan magnet melingkar kecil yang bisa ditangkap kabel di dekatnya. Di jalur telepon, crosstalk membuat percakapan lain ikut terdengar | Pasangan kabel sirkuit yang berlawanan **dipilin bersama (twisted)** sehingga crosstalk saling meniadakan |

Gambar efek interference:

1. Sinyal digital murni dikirim.
2. Di media ada sinyal interference.
3. Sinyal digital terdistorsi oleh interference.
4. Komputer penerima membaca sinyal yang sudah berubah. Bit 0 terbaca sebagai bit 1.

Cara lain membatasi kerentanan copper cable terhadap electronic noise:

- Memilih jenis atau **category** kabel yang paling cocok untuk lingkungan jaringannya.
- Merancang cable infrastructure agar menghindari sumber interference yang diketahui di struktur bangunan.
- Memakai teknik pemasangan yang benar, termasuk handling dan **termination** kabel.

### 4.3.2 Types of Copper Cabling

Tiga jenis utama copper media:

1. **Unshielded Twisted-Pair (UTP)**
2. **Shielded Twisted-Pair (STP)**
3. **Coaxial**

### 4.3.3 Unshielded Twisted-Pair (UTP)

- UTP adalah network media **paling umum**.
- Diterminasi dengan connector **RJ-45**, dipakai untuk menghubungkan host ke intermediate device seperti switch dan router.
- Di LAN, UTP terdiri dari **empat pasang kawat** berkode warna yang dipilin, lalu dibungkus **flexible plastic sheath**.
- Pilinan membantu melindungi dari interference kawat lain. Color code mengidentifikasi pasangan dan kawat, juga membantu saat termination.

Bagian UTP pada gambar:

1. **Outer jacket**: melindungi kawat tembaga dari kerusakan fisik.
2. **Twisted pairs**: melindungi sinyal dari interference.
3. **Color-coded plastic insulation**: mengisolasi kawat satu sama lain secara elektrik dan menandai setiap pasangan.

### 4.3.4 Shielded Twisted-Pair (STP)

- Perlindungan noise **lebih baik** dari UTP, tetapi **jauh lebih mahal dan lebih sulit dipasang**.
- Seperti UTP, STP memakai connector **RJ-45**.
- Menggabungkan **shielding** untuk menangkal EMI dan RFI dengan **wire twisting** untuk menangkal crosstalk.
- Agar shielding bekerja penuh, STP diterminasi dengan **shielded STP data connector** khusus. Kalau kabel **tidak di-ground dengan benar**, shield bisa berlaku seperti **antena** dan menangkap sinyal yang tidak diinginkan.
- STP pada gambar memakai empat pasang kawat yang masing-masing dibungkus **foil shield**, lalu seluruhnya dibungkus lagi dengan **metallic braid atau foil**.

Bagian STP pada gambar:

1. Outer jacket
2. Braided or foil shield
3. Foil shields
4. Twisted pairs

### 4.3.5 Coaxial Cable

**Coaxial (coax)** dinamai demikian karena ada **dua konduktor yang berbagi sumbu (axis) yang sama**.

Komponennya:

- **Copper conductor** di tengah untuk mengirim sinyal elektronik.
- **Flexible plastic insulation** yang mengelilingi copper conductor.
- **Woven copper braid atau metallic foil** yang menjadi kawat kedua dalam sirkuit sekaligus **shield** untuk konduktor dalam. Lapisan ini juga mengurangi EMI dari luar.
- **Cable jacket** untuk mencegah kerusakan fisik ringan.

Connector coax: **BNC** (*Bayonet Neill-Concelman*), **N type**, dan **F type**.

UTP sudah banyak menggantikan coax di instalasi Ethernet modern. Coax masih dipakai untuk:

- **Wireless installations**: menghubungkan antena ke perangkat wireless dan membawa energi **radio frequency (RF)** antara antena dan radio.
- **Cable internet installations**: cable service provider mengganti sebagian coax dan elemen amplifier dengan fiber-optic, tetapi kabel di dalam rumah pelanggan tetap coax.

Bagian coax pada gambar:

1. Outer jacket
2. Braided copper shielding
3. Plastic insulation
4. Copper conductor

### Perbandingan tiga jenis copper cable

| | UTP | STP | Coaxial |
|---|---|---|---|
| Penangkal interference | Twisting (cancellation) | Shielding + twisting | Shield (braid/foil) |
| Connector | RJ-45 | RJ-45 (shielded) | BNC, N type, F type |
| Biaya dan pemasangan | Murah, mudah | Lebih mahal, lebih sulit | Bervariasi |
| Penggunaan khas | LAN, media paling umum | Lingkungan dengan noise tinggi | Antena wireless, cable internet |

### Kuis 4.3 (Check Your Understanding)

| No | Pertanyaan | Jawaban |
|---|---|---|
| 1 | Which of the following attaches antennas to wireless devices? It can also be bundled with fiber-optic cabling for two-way data transmission. | **Coaxial** |
| 2 | Which of the following counters EMI and RFI by using shielding techniques and special connectors? | **STP** |
| 3 | Which of the following is the most common network media? | **UTP** |
| 4 | Which of the following terminates with BNC, N type and F type connectors? | **Coaxial** |

Nilai yang terekam: **100%**.

---

## 4.4 UTP Cabling

### 4.4.1 Properties of UTP Cabling

UTP adalah standar kabel di LAN. Terdiri dari empat pasang kawat tembaga berkode warna yang dipilin dan dibungkus flexible plastic sheath. Ukurannya yang kecil memudahkan instalasi.

UTP **tidak memakai shielding** untuk menangkal EMI dan RFI. Cable designer membatasi crosstalk dengan dua cara:

| Cara | Penjelasan |
|---|---|
| **Cancellation** | Kawat dipasangkan dalam satu sirkuit. Dua kawat sirkuit yang berdekatan menghasilkan medan magnet yang berlawanan, sehingga saling meniadakan dan juga meniadakan sinyal EMI dan RFI dari luar |
| **Variasi jumlah twist per pasangan** | Setiap pasangan dipilin dengan jumlah berbeda. Ada spesifikasi jumlah twist per meter (3,28 ft). Pada gambar, pasangan orange/orange-white dipilin lebih sedikit daripada blue/blue-white |

UTP sepenuhnya mengandalkan **cancellation effect** dari twisted pairs untuk membatasi signal degradation. Dengan cara ini twisted pairs melindungi dirinya sendiri (*self-shielding*).

### 4.4.2 UTP Cabling Standards and Connectors

UTP mengikuti standar dari **TIA/EIA**. Secara khusus **TIA/EIA-568** menetapkan commercial cabling standards untuk instalasi LAN dan paling sering dipakai. Elemen yang diatur:

- Cable types
- Cable lengths
- Connectors
- Cable termination
- Methods of testing cable

Karakteristik elektrik copper cabling didefinisikan oleh **IEEE**. IEEE memberi rating UTP berdasarkan performanya. Kabel dikelompokkan dalam **category** sesuai kemampuan membawa bandwidth yang lebih tinggi.

| Category | Keterangan dari materi |
|---|---|
| **Cat 3** | Awalnya untuk voice communication, lalu dipakai untuk data |
| **Cat 5** | Data, **100 Mbps**. Umum di Fast Ethernet **100BASE-TX** |
| **Cat 5e** | Data, **1000 Mbps**. Kini jenis **minimum** yang bisa diterima |
| **Cat 6** | Ada **separator** tambahan antar pasangan untuk kecepatan lebih tinggi, hingga **10 Gbps**. **Direkomendasikan** untuk bangunan baru |
| **Cat 6a** | Disebut sebagai salah satu category lain |
| **Cat 7** | Juga **10 Gbps**. Sebagian produsen menyebut kabel yang melebihi spesifikasi Cat 6a sebagai Cat 7 |
| **Cat 8** | **40 Gbps** |

Pada gambar, kabel Category 6 diberi label **(STP)**.

**Connector**

- UTP biasanya diterminasi dengan **RJ-45 connector**. TIA/EIA-568 mengatur color code kawat untuk **pin assignment (pinout)** kabel Ethernet.
- **RJ-45 plug** adalah komponen **male** yang di-*crimp* di ujung kabel.
- **RJ-45 socket** adalah komponen **female** di network device, wall outlet, cubicle partition, atau **patch panel**.
- Termination yang salah bisa menjadi sumber turunnya performa physical layer.
- **Bad termination**: kawat terbuka, pilinannya terlepas, dan tidak tertutup penuh oleh jacket.
- **Good termination**: pilinan kawat hanya dibuka sepanjang yang perlu untuk memasang connector.

> Catatan: cable termination yang tidak tepat bisa memengaruhi transmission performance.

### 4.4.3 Straight-through and Crossover UTP Cables

Situasi berbeda butuh wiring convention berbeda, artinya kawat dihubungkan ke pin RJ-45 dengan urutan yang berbeda.

| Cable Type | Standard | Application |
|---|---|---|
| **Ethernet Straight-through** | Kedua ujung T568A **atau** kedua ujung T568B | Menghubungkan network host ke network device seperti switch atau hub. Juga switch ke router |
| **Ethernet Crossover** | Satu ujung **T568A**, ujung lain **T568B** | Menghubungkan perangkat sejenis: host ke host, switch ke switch, router ke router |
| **Rollover** | **Cisco proprietary** | Menghubungkan serial port workstation ke **console port** router atau switch, memakai adapter |

- Straight-through adalah jenis network cable **paling umum**.
- Crossover kini dianggap **legacy** karena NIC memakai **auto-MDIX** (*automatic medium-dependent interface crossover*) untuk mendeteksi jenis kabel secara otomatis dan membuat koneksi internal.
- Salah memakai crossover atau straight-through biasanya tidak merusak perangkat, tetapi koneksi dan komunikasi tidak terjadi. Ini kesalahan umum, jadi memeriksa koneksi perangkat harus menjadi **langkah troubleshooting pertama** kalau tidak ada konektivitas.

**Tambahan: urutan warna pinout T568A dan T568B**

| Pin | T568A | T568B |
|---|---|---|
| 1 | White-Green | White-Orange |
| 2 | Green | Orange |
| 3 | White-Orange | White-Green |
| 4 | Blue | Blue |
| 5 | White-Blue | White-Blue |
| 6 | Orange | Green |
| 7 | White-Brown | White-Brown |
| 8 | Brown | Brown |

Perbedaannya hanya pasangan **orange dan green** yang bertukar posisi.

### 4.4.4 Activity: Cable Pinouts

Aktivitas menyusun warna kawat sesuai pinout TIA/EIA: pilih warna wire casing, lalu klik pin kabel untuk memasangnya. OCR hanya merekam judul "Pinout T568A", hasil aktivitasnya tidak terekam.

---

## 4.5 Fiber-Optic Cabling

### 4.5.1 Properties of Fiber-Optic Cabling

Fiber-optic cable lebih jarang dipakai daripada copper karena **mahal**, tetapi punya sifat yang membuatnya pilihan terbaik di situasi tertentu.

- Mengirim data **lebih jauh** dan dengan **bandwidth lebih tinggi** daripada media lain.
- **Attenuation lebih rendah** dan **sepenuhnya kebal terhadap EMI dan RFI**.
- Umum dipakai untuk menghubungkan network devices.
- Fiber adalah untaian **kaca sangat murni**, tipis, transparan, dan fleksibel, kira-kira sebesar rambut manusia.
- Bits di-encode sebagai **light impulses**. Kabel berfungsi sebagai **waveguide** atau "light pipe" yang membawa cahaya antar ujung dengan signal loss minimal.

Analogi dari materi: gulungan tisu dapur kosong sepanjang seribu meter yang bagian dalamnya dilapisi cermin, lalu laser pointer kecil mengirim kode Morse dengan kecepatan cahaya.

### 4.5.2 Types of Fiber Media

| | **Single-mode fiber (SMF)** | **Multimode fiber (MMF)** |
|---|---|---|
| Core | Sangat kecil, **9 µm** | Lebih besar, **50 sampai 62,5 µm** |
| Cladding | 125 µm | 125 µm |
| Light source | **Laser** (mahal), satu berkas cahaya | **LED** (murah) |
| Jalur cahaya | Satu jalur lurus (*single straight path*) | Banyak jalur, cahaya masuk dengan sudut berbeda (*multiple paths*) |
| Jarak | Ratusan kilometer | Bandwidth hingga **10 Gbps** pada link hingga **550 m** |
| Penggunaan | Long-distance telephony dan cable TV | **LAN** |
| Dispersion | Lebih kecil | **Lebih besar** |

Kedua jenis punya lapisan luar **polymeric coating**.

**Dispersion** adalah melebarnya light pulse seiring waktu. Dispersion yang lebih besar berarti signal strength makin hilang. Karena dispersion MMF lebih besar, MMF hanya bisa sampai sekitar **500 meter** sebelum signal loss.

> Materi menyebut dua angka untuk MMF: 550 m (untuk 10 Gbps) di bagian jenis fiber dan 500 m di bagian dispersion. Kuis memakai "approximately 500 meters".

### 4.5.3 Fiber-Optic Cabling Usage

Fiber-optic dipakai di empat jenis industri:

| Industri | Penggunaan |
|---|---|
| **Enterprise Networks** | Backbone cabling dan menghubungkan infrastructure devices |
| **Fiber-to-the-Home (FTTH)** | Layanan broadband always-on ke rumah dan usaha kecil |
| **Long-Haul Networks** | Service provider menghubungkan negara dan kota |
| **Submarine Cable Networks** | Solusi berkecepatan tinggi dan berkapasitas besar yang andal di lingkungan bawah laut hingga jarak transoceanic |

Fokus kursus ini adalah fiber di dalam enterprise. Materi menyarankan mencari "submarine cable telegeography map" di internet.

### 4.5.4 Fiber-Optic Connectors

Connector fiber menerminasi ujung fiber. Perbedaan utama antar jenis adalah **dimensi** dan **cara coupling**. Perusahaan memilih jenis connector sesuai peralatannya.

| Connector | Ciri |
|---|---|
| **ST** (*Straight-Tip*) | Salah satu jenis pertama. Terkunci dengan mekanisme **bayonet** "twist-on/twist-off" |
| **SC** (*Subscriber Connector*) | Kadang disebut square connector atau standard connector. Banyak dipakai di LAN dan WAN. Mekanisme **push-pull**. Untuk multimode dan single-mode |
| **LC Simplex** (*Lucent Connector*) | Versi lebih kecil dari SC. Kadang disebut little atau local connector. Cepat populer karena ukurannya kecil |
| **Duplex Multimode LC** | Mirip LC simplex, tetapi memakai **duplex connector** |

- Dulu cahaya hanya bisa merambat **satu arah** di fiber, jadi butuh **dua fiber** untuk **full-duplex**. Karena itu fiber patch cable menggabungkan dua fiber dengan sepasang connector single fiber.
- **Duplex connector** menerima fiber transmit dan receive dalam satu connector, seperti Duplex Multimode LC.
- Standar **BX** seperti **100BASE-BX** memakai **wavelength berbeda** untuk transmit dan receive lewat **satu fiber**.
- Sebagian switch dan router punya port yang mendukung connector fiber lewat transceiver **SFP** (*small form-factor pluggable*).

### 4.5.5 Fiber Patch Cords

Fiber patch cords dipakai untuk menghubungkan infrastructure devices. Warna jacket membedakan jenisnya:

| Jenis | Warna jacket |
|---|---|
| Single-mode | **Kuning** |
| Multimode | **Oranye** (atau **aqua/biru muda**) |

Contoh patch cord pada gambar:

- SC-SC Multimode Patch Cord
- LC-LC Single-mode Patch Cord
- ST-LC Multimode Patch Cord
- SC-ST Single-mode Patch Cord

> Catatan: fiber cable harus ditutup dengan plastic cap kecil saat tidak dipakai.

### 4.5.6 Fiber versus Copper

Di sebagian besar enterprise, fiber dipakai terutama sebagai **backbone cabling** untuk koneksi **point-to-point** dengan traffic tinggi antar data distribution facilities, serta untuk menghubungkan gedung di **multi-building campus**. Fiber cocok untuk itu karena tidak menghantarkan listrik dan signal loss-nya rendah.

| Implementation Issues | UTP Cabling | Fiber-Optic Cabling |
|---|---|---|
| Bandwidth supported | 10 Mb/s sampai 10 Gb/s | 10 Mb/s sampai 100 Gb/s |
| Distance | Relatif pendek (1 sampai 100 m) | Relatif panjang (1 sampai 100.000 m) |
| Immunity to EMI and RFI | Rendah | Tinggi (kebal sepenuhnya) |
| Immunity to electrical hazards | Rendah | Tinggi (kebal sepenuhnya) |
| Media and connector costs | Terendah | Tertinggi |
| Installation skills required | Terendah | Tertinggi |
| Safety precautions | Terendah | Tertinggi |

### Kuis 4.5 (Check Your Understanding)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which of the following fiber-optic cable types can help data travel approximately 500 meters? | **Multimode** | Dispersion MMF membatasi jarak sekitar 500 m |
| 2 | Which of the following fiber-optic cable types use light emitting diodes (LEDs) as a data light source transmitter? | **Multimode** | MMF memakai LED |
| 3 | Which of the following fiber-optic cable types use lasers in a single stream as a data light source transmitter? | **Single-mode** | SMF memakai laser, satu berkas cahaya |
| 4 | Which of the following fiber-optic cable types is used to connect long-distance telephony and cable TV applications? | **Single-mode** | SMF untuk jarak ratusan km |
| 5 | Which of the following fiber-optic cable types can travel approximately 100 km? | **Single-mode** | Hanya SMF yang menjangkau jarak sejauh itu |
| 6 | Which of the following fiber-optic cable types is used within a campus network? | **Multimode** | MMF populer di LAN karena LED-nya murah |

Nilai yang terekam: **83%** (5 dari 6 benar). OCR tidak merekam soal mana yang salah. Soal 2 muncul dua kali dengan pilihan berbeda, jadi kemungkinan jawabannya diubah.

---

## 4.6 Wireless Media

### 4.6.1 Properties of Wireless Media

Wireless adalah cara ketiga terhubung ke physical layer. Wireless media membawa **electromagnetic signals** yang merepresentasikan digit biner menggunakan **radio frequencies** atau **microwave frequencies**.

Wireless memberi **mobilitas terbesar** dibanding media lain, dan kini menjadi cara utama pengguna terhubung ke jaringan rumah dan enterprise.

Keterbatasan wireless:

| Keterbatasan | Penjelasan |
|---|---|
| **Coverage area** | Bekerja baik di ruang terbuka, tetapi bahan bangunan dan kontur lokasi membatasi jangkauan efektif |
| **Interference** | Mudah terganggu perangkat umum seperti cordless phone rumah, sebagian lampu fluorescent, microwave oven, dan komunikasi wireless lain |
| **Security** | Tidak butuh akses ke media fisik, sehingga perangkat dan pengguna yang tidak berwenang bisa mengakses transmisi. Network security adalah komponen utama administrasi wireless |
| **Shared medium** | WLAN beroperasi **half-duplex**: hanya satu perangkat yang bisa mengirim atau menerima pada satu waktu. Medianya dipakai bersama, jadi makin banyak pengguna, makin kecil bandwidth per pengguna |

Copper dan fiber tetap menjadi media paling populer untuk intermediate devices seperti router dan switch.

### 4.6.2 Types of Wireless Media

Standar IEEE dan industri telekomunikasi untuk wireless mencakup **data link layer dan physical layer**. Spesifikasi physical layer di standar itu mencakup:

- Data to radio signal encoding
- Frequency dan power of transmission
- Signal reception dan decoding requirements
- Antenna design dan construction

| Standar | IEEE | Ciri |
|---|---|---|
| **Wi-Fi** | **802.11** | Teknologi **WLAN**. Memakai protokol contention-based **CSMA/CA** (*carrier sense multiple access/collision avoidance*): wireless NIC harus **mendengarkan dulu** apakah channel kosong, lalu menunggu kalau ada perangkat lain yang sedang mengirim. Wi-Fi adalah trademark **Wi-Fi Alliance**, dipakai untuk perangkat WLAN bersertifikat berbasis IEEE 802.11 |
| **Bluetooth** | **802.15** | Standar **WPAN** (*wireless personal area network*). Memakai proses **device pairing**, jarak **1 sampai 100 m** |
| **WiMAX** | **802.16** | *Worldwide Interoperability for Microwave Access*. Topologi **point-to-multipoint** untuk wireless broadband access |
| **Zigbee** | **802.15.4** | Komunikasi **low data-rate** dan **low power**. Untuk aplikasi jarak pendek dengan baterai tahan lama. Dipakai di lingkungan industri dan **IoT**, seperti wireless light switch dan pengumpulan data perangkat medis |

> Catatan: cellular dan satellite juga bisa menyediakan konektivitas data, tetapi di luar cakupan modul ini.

### 4.6.3 Wireless LAN

WLAN umumnya membutuhkan:

| Perangkat | Fungsi |
|---|---|
| **Wireless Access Point (AP)** | Mengumpulkan sinyal wireless dari pengguna dan terhubung ke infrastruktur jaringan berbasis copper seperti Ethernet. Wireless router rumah dan usaha kecil menggabungkan fungsi **router, switch, dan access point** dalam satu perangkat (contoh pada gambar: **Cisco Meraki MX64W**) |
| **Wireless NIC adapters** | Memberi kemampuan wireless ke network host |

- Banyak standar WLAN berbasis Ethernet sudah muncul. Saat membeli perangkat wireless, pastikan **compatibility dan interoperability**.
- Manfaatnya: hemat biaya pemasangan kabel dan host mudah berpindah.
- Network administrator harus membuat dan menerapkan **security policies** yang ketat untuk melindungi WLAN dari akses tidak sah.

### 4.6.4 Check Your Understanding: Wireless Media

Instruksi: 4 soal, nilai minimal 70% untuk lulus, percobaan tidak terbatas, tanpa batas waktu.

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | True or false. Wireless is not well suited for enterprise networks. | **False** | Wireless kini cara utama pengguna terhubung ke jaringan enterprise |
| 2 | True or false. Wireless LANs operate in full-duplex allowing all devices to send or receive data at the same time so the number of users does not impact performance. | **False** | WLAN half-duplex, jumlah pengguna menurunkan bandwidth per pengguna |
| 3 | Which of the following wireless standards is best suited for industrial and IoT environments? | **Zigbee** | Low data-rate, low power, baterai tahan lama |
| 4 | Which of the following wireless standards is used for Personal Area Networks (PANs) and allows devices to communicate over distances of 1 to 100 meters? | **Bluetooth** | Standar WPAN dengan pairing, 1 sampai 100 m |

Nilai kuis ini tidak terekam.

### 4.6.5 Packet Tracer: Connect a Wired and Wireless LAN

Latihan memilih kabel yang tepat sesuai konfigurasi perangkat, menghubungkan perangkat di Packet Tracer, dan melihat **physical view** jaringan.

### 4.6.6 Lab: View Wired and Wireless NIC Information

- Part 1: Identify and Work with PC NICs.
- Part 2: Identify and Use the System Tray Network Icons.

---

## 4.7 Module Practice and Quiz

### 4.7.1 Packet Tracer: Physical Layer Exploration

Aktivitas **Packet Tracer Physical Mode (PTPM)**: menelusuri jalur fisik IP packet dari sebuah rumah di Monterey, California ke web server University of Hawaii (`www.hawaii.edu`) di Pulau Oahu. Pertanyaannya, jalur apa yang sebenarnya ditempuh paket dan bagaimana paket menyeberangi Samudra Pasifik. Aktivitas ini dikerjakan di Packet Tracer dan di komputer sendiri. Dua perangkat di lokasi yang sama tetapi memakai ISP berbeda kemungkinan besar menghasilkan jalur yang sangat berbeda.

### 4.7.2 Packet Tracer: Connect the Physical Layer

Menjelajahi opsi yang ada pada network devices, menentukan opsi yang memberi konektivitas yang dibutuhkan, lalu menambahkan **module** yang tepat dan menghubungkan perangkat.

### 4.7.3 What did I learn in this module?

Ringkasan 4.7.3 sudah tercakup di bagian 4.1 sampai 4.6. Satu hal yang hanya disebut di ringkasan: konektor fiber ada empat jenis, yaitu **ST, SC, LC, dan duplex multimode LC**.

### Kunci Jawaban Module Quiz

OCR hanya merekam satu soal ("1 of 1 Questions").

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which characteristic describes crosstalk? | **The distortion of the transmitted messages from signals carried in adjacent wires** | Crosstalk berasal dari kabel yang berdekatan |

Opsi pengecoh dan artinya:

- *The weakening of the network signal over long cable lengths* adalah **attenuation**.
- *The distortion of the network signal from fluorescent lighting* adalah **EMI/RFI**.
- *The loss of wireless signal over excessive distance from the access point* adalah keterbatasan **coverage area** wireless.

Nilai yang terekam: **100%**.

---

## Poin Kunci untuk Ujian

1. Physical layer menerima **frame** dari data link layer, meng-encode-nya menjadi sinyal, dan mengirim bits **satu per satu**. Di penerima, bits diteruskan ke **data link layer**.
2. Physical layer menangani **wired dan wireless**, bukan wired saja.
3. Standar TCP/IP ada di software dan diatur **IETF**. Standar physical layer ada di hardware dan diatur **ISO, TIA/EIA, ITU, ANSI, IEEE, FCC, ETSI**.
4. Tiga area standar physical layer: **physical components, encoding, signaling**.
5. Manchester: **0 = high ke low**, **1 = low ke high**, transisi di tengah bit period. 10BASE-T pakai Manchester, 100BASE-TX pakai 4B/5B, 1000BASE-T pakai 8B/10B.
6. Bentuk sinyal: copper = **electrical pulses**, fiber = **light**, wireless = **microwaves**.
7. **Bandwidth** = kapasitas media. **Throughput** = transfer bits nyata, biasanya di bawah bandwidth. **Goodput** = usable data, throughput dikurangi overhead. **Latency** = waktu tempuh termasuk delay, dibatasi link paling lambat.
8. Gangguan pada copper: **attenuation** (makin jauh makin lemah), **EMI/RFI** (ditangkal shielding dan grounding), **crosstalk** (ditangkal twisting).
9. **UTP** paling umum, RJ-45, mengandalkan **cancellation** dan variasi jumlah twist. **STP** memakai shielding, lebih mahal, harus di-ground supaya shield tidak jadi antena. **Coax** memakai BNC, N type, F type, untuk antena wireless dan cable internet.
10. Standar kabel UTP: **TIA/EIA-568**. Karakteristik elektrik oleh **IEEE**. Cat 5e minimum, Cat 6 direkomendasikan untuk bangunan baru.
11. **Straight-through** untuk perangkat berbeda (host ke switch, switch ke router). **Crossover** untuk perangkat sejenis, kini digantikan **auto-MDIX**. **Rollover** (Cisco) untuk console port.
12. **SMF**: core 9 µm, laser, satu jalur, ratusan km, jacket kuning. **MMF**: core 50 sampai 62,5 µm, LED, banyak jalur, dispersion lebih besar, sekitar 500 m, untuk LAN dan campus, jacket oranye atau aqua.
13. Connector fiber: **ST** (bayonet), **SC** (push-pull), **LC** (kecil), **duplex multimode LC**. **SFP** untuk port fiber di switch dan router.
14. Fiber kebal EMI/RFI dan bahaya listrik, tetapi biaya, keterampilan instalasi, dan safety precautions paling tinggi.
15. Wireless: **half-duplex**, shared medium. Keterbatasan: coverage area, interference, security, shared medium.
16. **Wi-Fi 802.11** (WLAN, CSMA/CA), **Bluetooth 802.15** (WPAN, 1 sampai 100 m), **WiMAX 802.16** (point-to-multipoint broadband), **Zigbee 802.15.4** (low power, IoT).
