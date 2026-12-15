# Checkpoint Exam: Physical Layer, Data Link Layer, dan Ethernet Switching (Modul 4 sampai 7)

Sumber: dua kali OCR `modul.md`. Percobaan 1 diambil 8 sampai 9 Desember 2026 pukul 23.20 sampai 00.01, dan percobaan 2 diambil 9 Desember 2026 pukul 01.05 sampai 01.18. Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

| Keterangan | Percobaan 1 | Percobaan 2 |
|---|---|---|
| Jumlah soal | 34 | 34 |
| Nilai yang terekam | **35%** (sekitar 12 dari 34 benar) | **74%** (sekitar 25 dari 34 benar) |
| Status | Belum lulus | **Lulus** (batas 70%) |

Nilai per Learning Objective pada percobaan 2:

| Objective | Nilai |
|---|---|
| Network Basics Protocols: Physical Layer | **72.7%** |
| Network Basics Protocols: Data Link Layer | **60%** |
| Objective ketiga (kemungkinan Ethernet Operations) | Tidak terbaca di OCR |

Cakupan: Modul 4 sampai 7. Soal yang terekam hanya berasal dari Modul 4 (Physical Layer), Modul 6 (Data Link Layer), dan Modul 7 (Ethernet Switching). Tidak ada soal Modul 5 (Number Systems) yang terekam.

Soal diambil dari bank soal, jadi urutan dan sebagian soal berbeda di tiap percobaan. **Nomor soal di tabel per modul mengikuti percobaan 1.** Soal yang hanya muncul di percobaan 2 ada di bagian [Soal Baru dari Percobaan 2](#soal-baru-dari-percobaan-2), dan nomor kedua percobaan dicocokkan di bagian [Pemetaan Nomor Soal](#pemetaan-nomor-soal).

OCR tidak merekam soal mana saja yang salah. Kunci disusun dari materi Modul 4 sampai 7. Kolom "Terekam dipilih" hanya diisi jika tanda pilihan terbaca jelas di OCR, dan baris yang terekam salah ditandai **(salah)**. Gambar untuk soal 1, 28, dan 29 tidak terekam.

---

## Modul 4: Physical Layer

| No | Pertanyaan | Jawaban | Alasan | Terekam dipilih |
|---|---|---|---|---|
| 1 | Refer to the graphic. What type of cabling is shown? | Tergantung gambar | Gambar tidak terekam. Ciri pembeda: **UTP** tanpa pelindung, **STP** punya foil atau braid pelindung, **coax** punya satu konduktor tengah, **fiber** berisi serat kaca | UTP |
| 2 | In addition to the cable length, what two factors could interfere with the communication carried over UTP cables? (Choose two.) | **crosstalk** dan **electromagnetic interference** | Gangguan sinyal pada tembaga: EMI/RFI dan crosstalk | Interferensi elektromagnetik (tanda pada crosstalk tidak jelas) |
| 3 | The network throughput appears lower than the bandwidth expected. Which three factors could influence the differences in throughput? (Choose three.) | **the amount of traffic that is currently crossing the network**, **the type of traffic that is crossing the network**, **the latency that is created by the number of network devices that the data is crossing** | Throughput dipengaruhi jumlah trafik, jenis trafik, dan latency | Jumlah lalu lintas (pilihan lain tidak jelas) |
| 4 | What are two characteristics of fiber-optic cable? (Choose two.) | **It is not affected by EMI or RFI.** dan **It is more expensive than UTP cabling is.** | 4 pasang kabel, cancellation, dan foil per pasang adalah ciri kabel tembaga | |
| 5 | What is a primary role of the Physical layer in transmitting data on the network? | **create the signals that represent the bits in each frame on to the media** | Menentukan path = Layer 3. Media access dan physical addressing = Layer 2 | |
| 6 | With the use of unshielded twisted-pair copper wire in a network, what causes crosstalk within the cable pairs? | **the magnetic field around the adjacent pairs of wire** | Crosstalk = gangguan medan magnet dari pasangan kabel di sebelahnya. Pantulan sinyal bukan crosstalk | Tanda terbaca di *reflection of the electrical wave*, kemungkinan **salah** |
| 28 | Refer to the exhibit. The PC is connected to the console port of the switch. All the other connections are made through FastEthernet links. Which types of UTP cables can be used to connect the devices? | Umumnya **1 - rollover, 2 - crossover, 3 - straight-through** | PC ke console port selalu **rollover**, perangkat sejenis (switch ke switch) **crossover**, perangkat berbeda jenis (switch ke router) **straight-through**. Gambar tidak terekam, jadi cocokkan nomor 1, 2, 3 dengan gambarnya | |
| 29 | Refer to the exhibit. What is wrong with the displayed termination? | Umumnya **The untwisted length of each wire is too long.** | Bagian kabel yang tidak terpilin harus sependek mungkin agar crosstalk kecil. Gambar tidak terekam | |
| 30 | What makes fiber preferable to copper cabling for interconnecting buildings? (Choose three.) | **limited susceptibility to EMI/RFI**, **greater distances per cable run**, **greater bandwidth potential** | Fiber lebih sulit di-terminate dan biaya pasangnya lebih mahal | |
| 31 | What does the term "attenuation" mean in data communication? | **loss of signal strength as distance increases** | Kebocoran sinyal antar-pasangan kabel adalah crosstalk | |
| 32 | What OSI physical layer term describes the amount of time, including delays, for data to travel from one point to another? | **latency** | Bandwidth = kapasitas, throughput = transfer nyata, goodput = data berguna | |

---

## Modul 6: Data Link Layer

| No | Pertanyaan | Jawaban | Alasan | Terekam dipilih |
|---|---|---|---|---|
| 8 | Which three basic parts are common to all frame types supported by the data link layer? (Choose three.) | **header**, **data**, **trailer** | Type field dan CRC adalah isi header atau trailer. MTU size bukan bagian frame | MTU size, **salah** |
| 9 | What is a characteristic of the LLC sublayer? | **It places information in the frame allowing multiple Layer 3 protocols to use the same network interface and media.** | Delimitation adalah tugas MAC. Logical addressing adalah tugas Layer 3 | |
| 10 | What is contained in the trailer of a data-link frame? | **error detection** | Trailer berisi FCS | |
| 11 | Which two statements describe the services provided by the data link layer? (Choose two.) | **It packages various Layer 3 PDUs into a frame format that is compatible with the network interface.** dan **It manages the access of frames to the network media.** | Path dan end-to-end addressing adalah Layer 3. Reliable delivery dan flow control adalah Layer 4 | |
| 12 | Which physical WAN topology provides high availability and connects some, but not all, remote sites? | **partial mesh** | Full mesh menghubungkan semua site | |
| 13 | Which statement describes an extended star topology? | **End devices connect to a central intermediate device, which in turn connects to other central intermediate devices.** | Extended star = beberapa star yang saling terhubung | |
| 26 | Which two statements describe features or functions of the logical link control sublayer in Ethernet standards? (Choose two.) | **Logical link control is implemented in software.** dan **The data link layer uses LLC to communicate with the upper layers of the protocol suite.** | Header/trailer dan penempatan frame ke media adalah tugas MAC. LLC ada di **IEEE 802.2**, bukan 802.3 | |
| 33 | Which two functions are performed at the MAC sublayer of the OSI data link layer? (Choose two.) | **Implements a trailer to detect transmission errors.** dan **Provides synchronization between source and target nodes.** | Frame delimiting di MAC memberi sinkronisasi. Tiga opsi lain adalah fungsi LLC | *Adds Layer 2 control information*, **salah** (itu LLC) |

---

## Modul 7: Ethernet Switching

| No | Pertanyaan | Jawaban | Alasan | Terekam dipilih |
|---|---|---|---|---|
| 7 | Which two fields or features does Ethernet examine to determine if a received frame is passed to the data link layer or discarded by the NIC? (Choose two.) | **Frame Check Sequence** dan **minimum frame size** | Frame yang FCS-nya tidak cocok atau di bawah 64 bytes (runt) dibuang | |
| 14 | What three items are contained in an Ethernet header and trailer? (Choose three.) | **source MAC address**, **destination MAC address**, **error-checking information** | IP address ada di header Layer 3, bukan di Ethernet frame header | |
| 15 | What is the function of the CRC value that is found in the FCS field of a frame? | **to verify the integrity of the received frame** | | |
| 16 | When the store-and-forward method of switching is in use, what part of the Ethernet frame is used to perform an error check? | **CRC in the trailer** | | |
| 17 | Which frame forwarding method receives the entire frame and performs a CRC check to detect errors before forwarding the frame? | **store-and-forward switching** | | |
| 18 | Which switching method has the lowest level of latency? | **fast-forward** | Fast-forward langsung meneruskan setelah membaca destination MAC | |
| 19 | What are two examples of the cut-through switching method? (Choose two.) | **fast-forward switching** dan **fragment-free switching** | Dua varian cut-through | |
| 20 | Two modern switches are connected using a straight-through cable. The switches are new and have never been configured. Which three statements are correct? (Choose three.) | **The link between switches will work as full-duplex.**, **The link between the switches will work at the fastest speed that is supported by both switches.**, **The auto-MDIX feature will configure the interfaces eliminating the need for a crossover cable.** | Switch baru default memakai autonegotiation dan auto-MDIX | *Duplex has to be manually configured*, auto-MDIX, dan *connection will not be possible*. **Salah**, dua dari tiga pilihan keliru |
| 21 | Which switching method uses the CRC value in a frame? | **store-and-forward** | | |
| 22 | Which is a multicast MAC address? | **01-00-5E-00-00-03** | 01-00-5E = IPv4 multicast. FF-FF-FF-FF-FF-FF = broadcast | |
| 23 | What is the purpose of the FCS field in a frame? | **to determine if errors occurred in the transmission and reception** | | |
| 24 | What are two actions performed by a Cisco switch? (Choose two.) | **using the source MAC addresses of frames to build and maintain a MAC address table** dan **utilizing the MAC address table to forward frames via the destination MAC address** | Switch tidak membuat routing table dan tidak memakai IP address. Entri tabel diambil dari source MAC, bukan destination MAC | |
| 25 | What is the auto-MDIX feature? | **It enables a device to automatically configure an interface to use a straight-through or a crossover cable.** | Speed dan duplex diatur oleh autonegotiation | |

### Soal 27: PT Activity

**Pertanyaan:** Open the PT Activity. Which port does Switch0 use to send frames to the host with the IPv4 address 10.1.1.5?

Opsi: **Fa0/11**, **Fa0/1**, **Fa0/9**, **Fa0/5**.

Yang terekam dari percobaanmu di Packet Tracer:

| Perintah di Switch0 | Hasil |
|---|---|
| `show mac address-table` | **Kosong** |
| `ping 10.1.1.5` dan `ping 10.1.1.1` | **Success rate 0 percent (0/5)** |
| `show ip interface` | `Vlan1 is administratively down`, switch tidak punya IP |
| `show interfaces` | Port yang **up**: Fa0/1, Fa0/4, Fa0/6, Fa0/8, Fa0/11, Fa0/15 |

Ping dari switch gagal karena **Switch0 tidak punya IP address** (interface VLAN 1 down). Ini wajar untuk Layer 2 switch yang belum dikonfigurasi. MAC address table kosong karena belum ada trafik yang lewat.

**Tambahan: cara yang benar mengerjakan soal ini**

1. Klik host lain di topologi, misalnya yang ber-IP 10.1.1.1. Buka **Desktop > Command Prompt** lalu jalankan `ping 10.1.1.5`. Trafik ini membuat switch mempelajari MAC kedua host.
2. Klik host 10.1.1.5 dan jalankan `ipconfig /all` untuk mencatat **Physical Address** (MAC)-nya.
3. Kembali ke Switch0 dan jalankan `show mac address-table`. Cari MAC host 10.1.1.5. Kolom **Ports** menunjukkan jawabannya.

Dari keempat opsi, hanya **Fa0/11** yang berstatus up (Fa0/5 berstatus down, sedangkan status Fa0/9 tidak terekam). Banyak kunci jawaban yang beredar juga menyebut Fa0/11. Meski begitu, pastikan dulu dengan langkah di atas, karena topologi ujian bisa berbeda.

Soal ini muncul lagi di percobaan 2 dengan nomor dan opsi yang sama (Fa0/11, Fa0/5, Fa0/9, Fa0/1). Pilihanmu di percobaan 2 tidak terbaca jelas di OCR.

---

## Soal Baru dari Percobaan 2

Nomor di tabel ini mengikuti percobaan 2.

### Modul 4: Physical Layer

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 6 | Match the situation with the appropriate use of network media. | Lihat tabel di bawah | Pilihan dropdown yang tersedia: **Copper Cables**, **Wireless**, **Fiber Optic**. Teks situasinya tidak terekam di OCR |
| 32 | What OSI physical layer term describes the measure of the transfer of bits across a medium over a given period of time? | **throughput** | Bandwidth = kapasitas, latency = waktu tempuh termasuk delay, goodput = data yang berguna saja. Bedakan dengan soal 32 di percobaan 1, yang jawabannya **latency** |

**Tambahan: pasangan yang biasa dipakai di soal matching ini**

| Media | Situasi |
|---|---|
| **Copper Cables** | Horizontal cabling structure, desktop PC di kantor perusahaan |
| **Fiber Optic** | Backbone cabling di perusahaan, long-haul network |
| **Wireless** | Coffee shop, ruang tunggu rumah sakit |

Pasangan di atas berasal dari soal sejenis yang beredar, bukan dari OCR. Cocokkan dengan teks situasi yang muncul di ujianmu.

### Modul 6: Data Link Layer

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 7 | What are three ways that media access control is used in networking? (Choose three.) | **Media access control provides placement of data frames onto the media.**, **Ethernet utilizes CSMA/CD.**, **Data link layer protocols define the rules for access to different media.** | Yang deterministic adalah **controlled access**, bukan contention-based. 802.11 memakai **CSMA/CA**. Controlled access justru tidak mengalami collision |
| 9 | Which media communication type does not require media arbitration in the data link layer? | **full-duplex** | Full-duplex tidak butuh access control karena kedua arah bisa mengirim bersamaan |
| 10 | During the encapsulation process, what occurs at the data link layer for a PC connected to an Ethernet network? | **The physical address is added.** | Logical address dan IP address ditambahkan di Layer 3, port number di Layer 4 |
| 33 | Which two functions are performed at the MAC sublayer of the OSI data link layer? (Choose two.) | **Provides synchronization between source and target nodes.** dan **Integrates various physical technologies.** | Versi soal ini punya opsi berbeda dari percobaan 1. *Adds Layer 2 control information*, *Communicates between the networking software...*, dan *Enables IPv4 and IPv6...* adalah fungsi LLC |

### Modul 7: Ethernet Switching

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 18 | Which advantage does the store-and-forward switching method have compared with the cut-through switching method? | **frame error checking** | Store-and-forward memeriksa CRC sebelum meneruskan. Cut-through lebih cepat, bukan store-and-forward |
| 19 | What is one advantage of using the cut-through switching method instead of the store-and-forward switching method? | **has a lower latency appropriate for high-performance computing applications** | Membuang frame invalid adalah keunggulan store-and-forward. Keputusan forwarding memakai **destination** MAC, bukan source MAC |
| 22 | Refer to the exhibit. What is the destination MAC address of the Ethernet frame as it leaves the web server if the final destination is PC1? | **00-60-2F-3A-07-DD** (interface router di jaringan web server) | Lihat penjelasan di bawah |
| 34 | What action will occur if a host receives a frame with a destination MAC address it does not recognize? | **The host will discard the frame.** | NIC membuang frame yang destination MAC-nya tidak cocok |

**Penjelasan soal 22.** Gambarnya terekam sebagian. Yang terbaca:

| Perangkat | IP | MAC |
|---|---|---|
| PC1 | 192.168.1.1 (kemungkinan) | 00-60-2F-3A-07-BB |
| Interface router di sisi PC1 | | 00-60-2F-3A-07-CC |
| Web Server | 192.168.5.10 (terbaca `192.168.510`) | 00-60-2F-3A-07-AA (kemungkinan) |
| Interface router di sisi web server | | 00-60-2F-3A-07-DD |

PC1 dan web server berada di jaringan berbeda, jadi frame dari web server tidak bisa langsung ditujukan ke MAC PC1. Frame dikirim ke **MAC default gateway**, yaitu interface router di jaringan web server (**DD**). Router lalu membuat frame baru dengan destination MAC PC1 (BB). Prinsipnya ada di `modul-citn-6.md` bagian 6.3.3 dan `modul-citn-7.md` bagian 7.3.5. Karena gambar rusak, cocokkan kembali posisi MAC DD dengan gambar aslinya.

### Catatan pilihan di percobaan 2

- **Soal 20** (contoh cut-through): tanda di OCR terbaca pada *store-and-forward switching*. Jika benar terpilih, jawaban ini **salah**. Jawabannya fast-forward dan fragment-free.
- **Soal 22**: tanda terbaca di opsi BB dan AA, sehingga kemungkinan **salah**.
- **Soal 3, 4, 5, dan 31** tidak terekam di OCR.

---

## Pemetaan Nomor Soal

| Percobaan 2 | Percobaan 1 | Topik |
|---|---|---|
| 1 | 2 | Gangguan pada kabel UTP |
| 2 | 3 | Throughput lebih rendah dari bandwidth |
| 3, 4, 5 | | Tidak terekam |
| 6 | | **Baru**: matching media |
| 7 | | **Baru**: media access control |
| 8 | 10 | Isi trailer |
| 9 | | **Baru**: full-duplex tanpa media arbitration |
| 10 | | **Baru**: physical address ditambahkan di data link layer |
| 11 | 8 | Tiga bagian dasar frame |
| 12 | 11 | Layanan data link layer |
| 13 | 15 | Fungsi CRC |
| 14 | 12 | Partial mesh |
| 15 | 9 | Karakteristik LLC |
| 16 | 22 | Multicast MAC |
| 17 | 21 | Switching method yang memakai CRC |
| 18 | | **Baru**: keunggulan store-and-forward |
| 19 | | **Baru**: keunggulan cut-through |
| 20 | 19 | Contoh cut-through |
| 21 | 25 | Auto-MDIX |
| 22 | | **Baru**: destination MAC dari web server |
| 23 | 18 | Latency terendah |
| 24 | 16 | Error check pada store-and-forward |
| 25 | 23 | Fungsi FCS |
| 26 | 17 | Store-and-forward |
| 27 | 27 | PT Activity |
| 28 | 28 | Jenis kabel UTP |
| 29 | 31 | Attenuation |
| 30 | 30 | Fiber vs copper antar-gedung |
| 31 | | Tidak terekam |
| 32 | | **Baru**: throughput (beda dengan soal 32 percobaan 1, latency) |
| 33 | 33 | Fungsi MAC sublayer (opsi berbeda) |
| 34 | | **Baru**: host membuang frame |

Soal percobaan 1 yang tidak muncul di bagian percobaan 2 yang terekam: 1, 4, 5, 6, 7, 13, 14, 20, 24, 26, 29, 32.

---

## Pola Kesalahan dan Yang Perlu Diulang

Nilai per objective di percobaan 2 menunjukkan **Data Link Layer (60%)** sebagai bagian terlemah, disusul **Physical Layer (72.7%)**. Nomor soal di tabel ini mengikuti percobaan 1, kecuali yang diberi tanda P2 (percobaan 2).

| Topik | Soal | Materi yang perlu dibaca ulang |
|---|---|---|
| Fungsi LLC vs MAC | 9, 26, 33, P2-33 | `modul-citn-6.md` bagian 6.1.2, `modul-citn-7.md` bagian 7.1.2 |
| Media access control, half dan full duplex | P2-7, P2-9 | `modul-citn-6.md` bagian 6.2.5 sampai 6.2.8 |
| Alamat Layer 2 di setiap hop | P2-22 | `modul-citn-6.md` bagian 6.3.3, `modul-citn-7.md` bagian 7.3.5 |
| Store-and-forward vs cut-through | 17, 18, 19, P2-18, P2-19 | `modul-citn-7.md` bagian 7.4.1 dan 7.4.2 |
| Autonegotiation dan auto-MDIX | 20, 25 | `modul-citn-7.md` bagian 7.4.4 dan 7.4.5 |
| Bagian dasar frame | 8, 10, 14 | `modul-citn-6.md` bagian 6.3 |
| Gangguan sinyal tembaga, fiber vs copper, throughput dan latency | 2, 3, 4, 6, 29, 30, 31, 32, P2-6, P2-32 | `modul-citn-4.md` bagian 4.2, 4.3, 4.4, dan 4.5.6 |
| Jenis kabel UTP (straight-through, crossover, rollover) | 28 | `modul-citn-4.md` bagian 4.4.3 |
| Membaca MAC address table di PT | 27 | `modul-citn-7.md` bagian 7.3 |

**Tambahan: cara cepat membedakan LLC dan MAC**

| LLC (IEEE 802.2) | MAC (IEEE 802.3, 802.11, 802.15) |
|---|---|
| Software (driver) | Hardware (NIC) |
| Berkomunikasi dengan upper layers | Berhubungan dengan media dan mengintegrasikan berbagai teknologi physical layer |
| Menambahkan Layer 2 control information | Menambahkan header dan trailer (encapsulation) |
| Mengidentifikasi network layer protocol, sehingga IPv4 dan IPv6 bisa memakai interface yang sama | Addressing, frame delimiting (sinkronisasi), error detection (FCS) |
| | Media access control (CSMA/CD, CSMA/CA) |
