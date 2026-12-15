# Checkpoint Exam: Communicating Between Networks (Modul 8 sampai 10)

Sumber: dua kali OCR pada 15 Desember 2026. Percobaan 1 (`md-sampah/modulExam8-10.md`) diambil pukul 20.41 sampai 20.59, dan percobaan 2 (`modul.md`) pukul 21.08 sampai 21.42. Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

| Keterangan | Percobaan 1 | Percobaan 2 |
|---|---|---|
| Jumlah soal | 33 | 33 |
| Nilai yang terekam | **27%** (sekitar 9 dari 33 benar) | **73%** (sekitar 24 dari 33 benar) |
| Status | Belum lulus | **Lulus** (batas 70%) |

Nilai per Learning Objective:

| Objective | Modul terkait | Percobaan 1 | Percobaan 2 |
|---|---|---|---|
| Network Basics: Protocols, Network Layer | Modul 8 | 18.2% | **66.7%** |
| Basic Device Management: Initial Device Config, CLI | Modul 10 | 26.9% | **75%** |
| Network Basics: Communications, ARP | Modul 9 | 38.5% | Tidak terbaca di OCR |

Soal diambil dari bank soal, jadi urutan dan sebagian soal berbeda di tiap percobaan. **Nomor soal di tabel per modul mengikuti percobaan 1.** Sebelas soal yang hanya muncul di percobaan 2 ada di bagian [Soal Baru dari Percobaan 2](#soal-baru-dari-percobaan-2), dan nomor kedua percobaan dicocokkan di bagian [Pemetaan Nomor Soal](#pemetaan-nomor-soal).

OCR tidak merekam soal mana saja yang salah, jadi kunci disusun dari materi Modul 8 sampai 10. Pilihanmu yang masih bisa dibaca atau diduga ada di bagian [Pilihanmu yang Terekam](#pilihanmu-yang-terekam).

---

## Modul 8: Network Layer

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which parameter does the router use to choose the path to the destination when there are multiple routes available? | **the lower metric value that is associated with the destination network** | Metric terkecil = jalur terbaik |
| 2 | When transporting data from real-time applications, such as streaming audio and video, which field in the IPv6 header can be used to inform the routers and switches to maintain the same path for the packets in the same conversation? | **Flow Label** | Packet dengan Flow Label sama diperlakukan sama. Traffic Class mengatur prioritas |
| 3 | What is a basic characteristic of the IP protocol? | **connectionless** | IP bersifat connectionless, best effort, dan media independent. Segmentasi dan pengiriman yang reliable adalah tugas Layer 4 |
| 4 | Why is NAT not needed in IPv6? | **Any host or user can get a public IPv6 network address because the number of available IPv6 addresses is extremely large.** | NAT dipakai di IPv4 karena alamat publiknya terbatas |
| 5 | A computer can access devices on the same network but cannot access devices on other networks. What is the probable cause of this problem? | **The computer has an invalid default gateway address.** | Jaringan lokal bisa diakses, jadi kabel dan IP address baik. Default gateway hanya dipakai untuk jaringan lain |
| 6 | Which field in the IPv4 header is used to prevent a packet from traversing a network endlessly? | **Time-to-Live** | TTL berkurang 1 di setiap router. Saat mencapai 0, packet dibuang |
| 7 | What information does the loopback test provide? | **The TCP/IP stack on the device is working correctly.** | Ping 127.0.0.1 tidak keluar dari host, jadi tidak menguji kabel, DHCP, atau konektivitas |
| 8 | How do hosts ensure that their packets are directed to the correct network destination? | **They have to keep their own local routing table that contains a route to the loopback interface, a local network route, and a remote default route.** | Host punya routing table sendiri. Default gateway tidak dipakai untuk semua packet |
| 9 | What routing table entry has a next hop address associated with a destination network? | **Remote routes** | Directly connected route dan local route hanya mencantumkan interface |
| 26 | Refer to the exhibit. A user PC has successfully transmitted packets to www.cisco.com. Which IP address does the user PC target in order to forward its data off the local network? | **172.20.0.254** | Hop pertama di `tracert` adalah default gateway |
| 29 | What will happen if the default gateway address is incorrectly configured on a host? | **The host cannot communicate with hosts in other networks.** | Komunikasi lokal dan ping 127.0.0.1 tetap berjalan |
| 31 | Which term describes a field in the IPv4 packet header that contains a 4-bit binary value set to 0100? | **Version** | 0100 = 4, yaitu IPv4. Di IPv6 nilainya 0110 |

**Exhibit soal 26:**

```
PC> tracert www.cisco.com
Tracing route to 172.24.2.1 over a maximum of 30 hops:
  1   1 ms   0 ms   0 ms   172.20.0.254      <- default gateway PC
  2   0 ms   0 ms   0 ms   172.20.1.18
  3   1 ms   1 ms   1 ms   172.20.1.1
  4   2 ms   0 ms   1 ms   172.20.1.22
  5   2 ms   2 ms   2 ms   172.24.255.17
  6   2 ms   2 ms   3 ms   172.24.255.13
  7   2 ms   1 ms   2 ms   172.24.255.4
  8   3 ms   1 ms   1 ms   172.24.2.1        <- tujuan akhir
Trace complete.
```

---

## Modul 9: Address Resolution

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 10 | Refer to the exhibit. PC1 has sent a frame addressed to PC3. What will the switch do with the frame? | **The switch will forward the frame to all ports except port 4.** | Lihat penjelasan di bawah |
| 11 | Which statement describes the treatment of ARP requests on the local link? | **They are received and processed by every device on the local network.** | ARP request adalah broadcast. Router tidak meneruskannya |
| 12 | What is the aim of an ARP spoofing attack? | **to associate IP addresses to the wrong MAC address** | Memenuhi MAC address table switch adalah serangan lain (MAC flooding) |
| 13 | Which destination address is used in an ARP request frame? | **FFFF.FFFF.FFFF** | 255.255.255.255 adalah broadcast IPv4, bukan MAC address |
| 14 | What important information is examined in the Ethernet frame header by a Layer 2 device in order to forward the data onward? | **destination MAC address** | Source MAC dipakai untuk **belajar**, destination MAC untuk **meneruskan** |
| 15 | Which two types of IPv6 messages are used in place of ARP for address resolution? (Choose two.) | **neighbor solicitation** dan **neighbor advertisement** | Padanan ARP request dan ARP reply |
| 16 | A network technician issues the `arp -d *` command on a PC after the router that is connected to the LAN is reconfigured. What is the result after this command is issued? | **The ARP cache is cleared.** | Untuk menampilkan isinya, pakai `arp -a` |
| 28 | What are two potential network problems that can result from ARP operation? (Choose two.) | **Network attackers could manipulate MAC address and IP address mappings in ARP messages with the intent of intercepting network traffic.** dan **On large networks with low bandwidth, multiple ARP broadcasts could cause data communication delays.** | Dua masalah ARP: spoofing dan broadcast. Entri static justru mempersulit ARP poisoning |
| 32 | What property of ARP forces all Ethernet NICs to process an ARP request? | **The destination MAC address FF-FF-FF-FF-FF-FF appears in the header of the Ethernet frame.** | Type 0x806 hanya memberi tahu NIC agar data diteruskan ke proses ARP |

**Penjelasan soal 10.** Isi MAC address table switch:

| Port | MAC Address | Perangkat |
|---|---|---|
| 1 | 12-34-56-78-9A-BF | PC4 |
| 2 | (kosong) | |
| 3 | 12-34-56-78-9A-BD | PC2 |
| 4 | (kosong) | |

1. PC1 (…9A-BC) mengirim frame ke PC3 (…9A-BE). MAC PC3 **tidak ada di tabel**, jadi frame ini *unknown unicast*.
2. Switch mem-flood frame ke **semua port kecuali port asal**.
3. PC1 tersambung ke port 4, jadi frame keluar dari port 1, 2, dan 3.

Posisi PC1 di port 4 saya simpulkan dari sisa gambar dan pilihan jawabannya. Cocokkan dengan gambar asli. Jika gambarnya berbeda, aturannya tetap: semua port kecuali port asal.

---

## Modul 10: Basic Router Configuration

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 18 | What are two functions of NVRAM? (Choose two.) | **to retain contents when power is removed** dan **to store the startup configuration file** | ARP table, routing table, dan running-config ada di RAM |
| 22 | What happens when the `transport input ssh` command is entered on the switch vty lines? | **Communication between the switch and remote users is encrypted.** | VTY hanya menerima SSH, sehingga Telnet ditolak. Username dan password diatur perintah lain (`login local`) |
| 23 | A router boots and enters setup mode. What is the reason for this? | **The configuration file is missing from NVRAM.** | Router tidak menemukan startup-config |
| 24 | Which three commands are used to set up secure access to a router through a connection to the console interface? (Choose three.) | **line console 0**, **password cisco**, **login** | `enable secret` mengamankan privileged EXEC. `line vty 0 4` untuk akses remote |
| 25 | The global configuration command `ip default-gateway 172.16.100.1` is applied to a switch. What is the effect of this command? | **The switch can be remotely managed from a host on another network.** | Alamat management diatur di SVI. Default gateway tidak membatasi frame yang diteruskan switch |
| 27 | PT Activity: Which interfaces in each router are active and operational? | **R1: G0/0 and S0/0/0, R2: G0/1 and S0/0/0** (bagian R2 perlu dicek) | Lihat penjelasan di bawah |
| 30 | What is the effect of using the `Router# copy running-config startup-config` command on a router? | **The contents of NVRAM will change.** | Isi RAM disalin ke NVRAM. Isi RAM sendiri tidak berubah |
| 33 | Refer to the exhibit. A network administrator is connecting a new host to the Registrar LAN. The host needs to communicate with remote networks. What IP address would be configured as the default gateway on the new host? | **192.168.225.223** | Alamat interface router di Registrar LAN, yaitu Gi0/1 |

### Soal matching

**Soal 17.** Match the description to the access method.

| Deskripsi | Jawaban |
|---|---|
| preferred out-of-band access method | **Console** |
| remote access via a dialup connection | **AUX** |
| remote access method that uses encryption | **SSH** |
| unsecure remote access | **Telnet** |

**Soal 19.** Match the configuration mode with the command that is available in that mode.

| Mode | Jawaban |
|---|---|
| `R1>` | **enable** |
| `R1#` | **copy running-config startup-config** |
| `R1(config)#` | **interface fastethernet 0/0** |
| `R1(config-line)#` | **login** |

**Soal 20.** Match the command with the device mode at which the command is entered.

| Perintah | Jawaban |
|---|---|
| service password-encryption | **`R1(config)#`** |
| login | **`R1(config-line)#`** |
| ip address 192.168.4.4 255.255.255.0 | **`R1(config-if)#`** |
| copy running-config startup-config | **`R1#`** |
| enable | **`R1>`** |

**Soal 21.** Match the phases to the functions during the boot up process of a Cisco router.

| Fase | Jawaban |
|---|---|
| phase 1 | **perform the POST and load the bootstrap program** |
| phase 2 | **locate and load the Cisco IOS software** |
| phase 3 | **locate and load the startup configuration file** |

Huruf pilihan (A, B, C, dan seterusnya) bisa teracak di percobaan berikutnya. Hafalkan pasangannya, bukan hurufnya.

### Soal 27: PT Activity

**Pertanyaan:** Open the PT activity. Which interfaces in each router are active and operational?

| Opsi | R1 | R2 |
|---|---|---|
| 1 | G0/0 dan S0/0/0 | G0/0 dan S0/0/0 |
| 2 | G0/1 dan S0/0/1 | G0/0 dan S0/0/1 |
| **3** | **G0/0 dan S0/0/0** | **G0/1 dan S0/0/0** |
| 4 | G0/0 dan S0/0/1 | G0/1 dan S0/0/1 |

Output R1 yang terekam dari Packet Tracer:

```
R1# show ip route
Gateway of last resort is not set
      192.168.20.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.168.20.0/24 is directly connected, GigabitEthernet0/0
L        192.168.20.1/32 is directly connected, GigabitEthernet0/0
      209.165.200.0/24 is variably subnetted, 2 subnets, 2 masks
C        209.165.200.224/30 is directly connected, Serial0/0/0
L        209.165.200.225/32 is directly connected, Serial0/0/0
```

- Routing table hanya memuat interface yang **up/up**. Jadi interface aktif di R1 adalah **G0/0 dan S0/0/0**, dan opsi 2 serta 4 gugur.
- Output R2 tidak terekam. Pilihan G0/1 untuk R2 berasal dari ingatan saya tentang pembahasan soal ini, **bukan dari OCR**. Pastikan sendiri di R2. Soal ini muncul lagi di percobaan 2 (nomor 30), tetapi output-nya tidak terekam.

**Tambahan: cara mengerjakannya.** Jalankan `show ip interface brief` di R1 dan R2, lalu pilih interface dengan Status **up** dan Protocol **up**.

### Exhibit soal 33

| Interface | Description | IP Address | Subnet Mask |
|---|---|---|---|
| **Gi0/1** | **Registrar LAN** | **192.168.225.223** | 255.255.255.0 |
| Gi0/0 | Manager LAN | 192.168.224.103 | 255.255.255.0 |
| S0/0/0 | ISP | 10.224.225.254 | 255.255.255.0 |
| S0/0/1 | Head Office WAN | 203.0.113.246 | 255.255.255.0 |

Pilihan lain yang menjebak adalah `192.168.225.1`. Alamat itu ada di jaringan yang sama, tetapi **bukan alamat interface router**. Default gateway tidak harus berakhiran `.1`.

---

## Soal Baru dari Percobaan 2

Nomor di bagian ini adalah nomor percobaan 2.

### Modul 8: Network Layer

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is one advantage that the IPv6 simplified header offers over IPv4? | **efficient packet handling** | Field header IPv6 lebih sedikit. Ukurannya justru lebih besar (40 bytes, IPv4 minimal 20 bytes), begitu juga alamatnya (128 bit) |
| 4 | What are two services provided by the OSI network layer? (Choose two.) | **routing packets toward the destination** dan **encapsulating PDUs from the transport layer** | Penempatan frame, collision detection, dan error detection adalah tugas Layer 2 |
| 23 | Which two functions are primary functions of a router? (Choose two.) | **path selection** dan **packet forwarding** | Microsegmentation adalah fungsi switch, flow control tugas Layer 4, dan domain name resolution tugas DNS |

### Modul 9: Address Resolution

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 10 | Under which two circumstances will a switch flood a frame out of every port except the port that the frame was received on? (Choose two.) | **The frame has the broadcast address as the destination address.** dan **The destination address is unknown to the switch.** | Keputusan flood dilihat dari **destination** MAC, bukan source MAC. Prinsipnya sama dengan soal 10 percobaan 1 |
| 14 | Where are IPv4 address to Layer 2 Ethernet address mappings maintained on a host computer? | **ARP cache** | Neighbor table untuk IPv6. MAC address table ada di switch |
| 15 | What statement describes the function of the Address Resolution Protocol? | **ARP is used to discover the MAC address of any host on the local network.** | ARP mencari **MAC**, bukan IP, dan hanya di jaringan **lokal** |
| 32 | What property of ARP allows hosts on a LAN to send traffic to remote networks? | **Local hosts learn the MAC address of the default gateway.** | Beda dengan soal 32 percobaan 1, yang menanyakan mengapa semua NIC memproses ARP request (jawabannya destination MAC broadcast) |

### Modul 10: Basic Router Configuration

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 5 | Within a production network, what is the purpose of configuring a switch with a default gateway address? | **The default gateway address is used to forward packets originating from the switch to remote networks.** | Hanya untuk packet dari switch itu sendiri. Host punya default gateway sendiri. Telnet dan SSH dari jaringan lokal tetap bisa tanpa default gateway |
| 21 | A new network administrator has been asked to enter a banner message on a Cisco device. What is the fastest way a network administrator could test whether the banner is properly configured? | **Exit privileged EXEC mode and press Enter.** | Banner tampil saat sesi baru dimulai. Reboot dan power cycle juga menampilkannya, tetapi lebih lama |
| 33 | Refer to the exhibit. A network administrator is connecting a new host to the Store LAN. The host needs to communicate with remote networks. What IP address would be configured as the default gateway on the new host? | **172.19.98.230** | Alamat interface router di Store LAN, yaitu Gi0/0 |

**Soal 26.** Match the commands to the correct actions.

| Aksi | Jawaban |
|---|---|
| provides security on the console | **`Router(config-line)# password class`** |
| configures a name on the router | **`Router(config)# hostname CL1`** |
| displays a message after accessing the router | **`Router(config)# banner motd #`** |

**Exhibit soal 33:**

| Interface | Description | IP Address | Subnet Mask |
|---|---|---|---|
| Gi0/1 | Branch LAN | 172.19.99.99 | 255.255.255.0 |
| **Gi0/0** | **Store LAN** | **172.19.98.230** | 255.255.255.0 |
| S0/0/0 | ISP | 10.98.99.254 | 255.255.255.0 |
| S0/0/1 | Head Office WAN | 209.165.200.120 | 255.255.255.0 |

Jebakannya sama dengan soal 33 percobaan 1: `172.19.98.1` ada di jaringan yang benar, tetapi bukan alamat interface router. Cari nama LAN di `description`, lalu ambil IP address interface itu.

---

## Pemetaan Nomor Soal

| Percobaan 2 | Percobaan 1 | Topik |
|---|---|---|
| 1 |  | **Baru**: keunggulan header IPv6 |
| 2 | 3 | Karakteristik IP |
| 3 | 5 | Tidak bisa mengakses jaringan lain |
| 4 |  | **Baru**: layanan network layer |
| 5 |  | **Baru**: tujuan default gateway di switch |
| 6 | 9 | Remote routes |
| 7 | 7 | Loopback test |
| 8 | 2 | Flow Label |
| 9 | 4 | NAT tidak perlu di IPv6 |
| 10 |  | **Baru**: kapan switch mem-flood frame |
| 11 | 11 | Perlakuan ARP request |
| 12 | 12 | ARP spoofing |
| 13 | 15 | Pesan pengganti ARP di IPv6 |
| 14 |  | **Baru**: ARP cache |
| 15 |  | **Baru**: fungsi ARP |
| 16 | 13 | Destination address ARP request |
| 17 | 23 | Setup mode |
| 18 | 25 | Efek `ip default-gateway` |
| 19 | 26 | Default gateway dari `tracert` |
| 20 | 19 | Matching mode dan perintah |
| 21 |  | **Baru**: menguji banner |
| 22 | 21 | Fase boot router |
| 23 |  | **Baru**: fungsi utama router |
| 24 | 17 | Metode akses |
| 25 | 18 | Fungsi NVRAM |
| 26 |  | **Baru**: matching perintah dan aksi |
| 27 | 28 | Masalah akibat ARP |
| 28 | 30 | Efek `copy running-config startup-config` |
| 29 | 29 | Default gateway salah di host |
| 30 | 27 | PT Activity |
| 31 | 31 | Field Version |
| 32 |  | **Baru**: ARP dan remote network |
| 33 |  | **Baru**: default gateway di Store LAN (soal serupa: 33) |

Soal percobaan 1 yang tidak muncul di percobaan 2: 1, 6, 8, 10, 14, 16, 20, 22, 24, 32, 33.

---

## Pilihanmu yang Terekam

### Percobaan 1

| No | Yang terbaca di OCR | Hasil |
|---|---|---|
| 26 | 172.24.1.22 | **Salah**. Alamat ini bahkan tidak ada di output `tracert`. Jawabannya 172.20.0.254 |
| 27 | R1: G0/0 dan S0/0/1, R2: G0/1 dan S0/0/1 | **Salah**. Interface serial R1 yang aktif adalah S0/0/0 |
| 33 | 192.168.225.1 | **Salah**. Jawabannya 192.168.225.223 |
| 24 | Kemungkinan *line console 0*, *password cisco*, *login* | Kemungkinan benar |
| 18 | Kemungkinan *retain contents* dan *startup configuration file* | Kemungkinan benar |
| 25 | Kemungkinan *limited to sending and receiving frames to and from the gateway* | Kemungkinan **salah** |

Soal 18, 24, dan 25 adalah dugaan: opsi yang disorot hilang dari hasil OCR setelah dipilih. Pilihan di soal 19 terekam, tetapi susunan hurufnya tidak bisa dibaca dengan pasti. Untuk hasil pastinya, buka **Review Assessment** di NetAcad.

### Percobaan 2

Tidak ada pilihan yang terbaca jelas. Empat pilihan berikut diduga dengan cara yang sama:

| No | Kemungkinan pilihanmu | Hasil |
|---|---|---|
| 12 | *associate IP addresses to the wrong MAC address* | Kemungkinan benar |
| 15 | *discover the MAC address of any host on the local network* | Kemungkinan benar |
| 18 | *can be remotely managed from a host on another network* | Kemungkinan benar, sedangkan di percobaan 1 (soal 25) kemungkinan salah |
| 21 | *Exit privileged EXEC mode and press Enter* | Kemungkinan benar |

---

## Yang Perlu Diulang

Network Layer tetap bagian terlemah di antara nilai yang terbaca (66.7% di percobaan 2), jadi dahulukan Modul 8. Nomor dengan tanda P2 adalah nomor percobaan 2.

| Topik | Soal | Materi yang perlu dibaca ulang |
|---|---|---|
| Field header IPv4 dan IPv6 | 2, 6, 31, P2-1 | `modul-citn-8.md` bagian 8.2.2 dan 8.3.4 |
| Layanan network layer, karakteristik IP, alasan IPv6 | 3, 4, P2-4 | `modul-citn-8.md` bagian 8.1, 8.3.1, dan 8.3.2 |
| Cara host mengirim packet, loopback, default gateway | 5, 7, 8, 26, 29 | `modul-citn-8.md` bagian 8.4 |
| Fungsi router dan routing table | 1, 9, P2-23 | `modul-citn-8.md` bagian 8.5 |
| Mode dan perintah IOS | 19, 20, 22, 24, P2-21, P2-26 | `modul-citn-2.md` bagian 2.2 dan 2.4, `modul-citn-10.md` bagian 10.1 |
| Metode akses (console, AUX, SSH, Telnet) | 17 | `modul-citn-2.md` bagian 2.1.4 |
| Memori dan proses boot | 18, 21, 23, 30 | `modul-citn-10.md` bagian 10.1.2 dan 10.4 |
| Status interface, default gateway host dan switch | 25, 27, 33, P2-5, P2-33 | `modul-citn-10.md` bagian 10.2.3, 10.3.1, dan 10.3.2 |
| ARP dan ND | 11, 12, 13, 15, 16, 28, 32, P2-14, P2-15, P2-32 | `modul-citn-9.md` bagian 9.2 dan 9.3 |
| Cara switch meneruskan frame | 10, 14, P2-10 | `modul-citn-7.md` bagian 7.3.1 sampai 7.3.3 |

**Tambahan: memori router**

| Memori | Isi | Hilang saat mati? |
|---|---|---|
| **RAM** | Running-config, routing table, ARP cache | Ya |
| **NVRAM** | Startup-config | Tidak |
| **Flash** | Cisco IOS | Tidak |
| **ROM** | Bootup instructions, POST, bootstrap | Tidak |

**Tambahan: pasangan yang mudah tertukar**

| Pasangan | Pembeda |
|---|---|
| Flow Label vs Traffic Class | Flow Label = perlakuan sama untuk satu alur. Traffic Class = prioritas |
| Destination MAC FF-FF-FF-FF-FF-FF vs Type 0x806 | Yang pertama membuat semua NIC memproses. Yang kedua menandai isinya ARP |
| `arp -a` vs `arp -d *` | Menampilkan vs menghapus ARP cache |
| Default gateway salah vs IP address salah | Gateway salah: jaringan lokal masih bisa. IP address salah: jaringan lokal biasanya ikut gagal |
| `enable secret` vs `line console 0` + `password` + `login` | Mengamankan privileged EXEC vs mengamankan console |
