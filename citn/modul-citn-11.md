# Rangkuman Modul 11: IPv4 Addressing (Cisco ITN)

Sumber: catatan OCR `modul110-113.md`, `modul114-116.md`, `modul117-119.md`, dan `modul1110.md` (diambil 15 sampai 16 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Calculate an IPv4 subnetting scheme to efficiently segment your network.

| Topic | Topic Objective |
|---|---|
| 11.1 IPv4 Address Structure | Mendeskripsikan struktur IPv4 address: network portion, host portion, dan subnet mask |
| 11.2 IPv4 Unicast, Broadcast, and Multicast | Membandingkan ciri dan kegunaan unicast, broadcast, dan multicast |
| 11.3 Types of IPv4 Addresses | Menjelaskan public, private, dan reserved IPv4 address |
| 11.4 Network Segmentation | Menjelaskan bagaimana subnetting membagi jaringan |
| 11.5 Subnet an IPv4 Network | Menghitung subnet untuk prefix /24 |
| 11.6 Subnet a /16 and a /8 Prefix | Menghitung subnet untuk prefix /16 dan /8 |
| 11.7 Subnet to Meet Requirements | Membuat skema alamat sesuai kebutuhan |
| 11.8 Variable Length Subnet Masking | Membuat skema alamat fleksibel dengan VLSM |
| 11.9 Structured Design | Menerapkan skema alamat VLSM |

---

## 11.0 Introduction

Masih banyak jaringan yang memakai IPv4 walaupun organisasinya sedang beralih ke IPv6. Karena itu administrator jaringan tetap harus menguasai IPv4 addressing. Modul ini membahas cara membagi jaringan menjadi **subnet** dan membuat **VLSM** (*variable-length subnet mask*). Subnetting mirip memotong pai menjadi potongan yang makin kecil.

---

## 11.1 IPv4 Address Structure

### 11.1.1 Network and Host Portions

IPv4 address adalah alamat hierarkis **32 bit** yang terdiri dari **network portion** dan **host portion**.

```
        Network Portion            | Host Portion
 192      .  168      .  10        | .  10
 11000000    10101000    00001010  |    00001010
```

| Bagian | Aturan |
|---|---|
| **Network portion** | Bit-nya harus **sama** untuk semua perangkat di satu jaringan |
| **Host portion** | Bit-nya harus **unik** untuk setiap host di jaringan itu |

Host tahu batas kedua bagian ini dari **subnet mask**.

### 11.1.2 The Subnet Mask

Pengaturan IPv4 di host:

| Pengaturan | Fungsi | Contoh |
|---|---|---|
| **IPv4 address** | Alamat unik host | 192.168.10.10 |
| **Subnet mask** | Menandai network portion dan host portion | 255.255.255.0 |
| **Default gateway** | Mencapai remote network | 192.168.10.1 |
| **DNS server** | Menerjemahkan nama domain ke IPv4 address | |

- Subnet mask adalah deretan **bit 1 berurutan**, diikuti **bit 0 berurutan**.
- Subnet mask dibandingkan dengan IPv4 address **bit demi bit dari kiri ke kanan**. Bit 1 menandai network portion, bit 0 menandai host portion.
- Subnet mask tidak berisi network portion atau host portion. Ia hanya menunjukkan letaknya.
- Proses mencari network portion disebut **ANDing**.

### 11.1.3 The Prefix Length

**Prefix length** adalah **jumlah bit 1 di subnet mask**, ditulis dengan **slash notation**. Contoh: `192.168.10.10 255.255.255.0` ditulis `192.168.10.10/24`, tanpa spasi. Network address juga disebut *prefix* atau *network prefix*.

| Subnet Mask | Biner | Prefix Length |
|---|---|---|
| 255.0.0.0 | 11111111.00000000.00000000.00000000 | /8 |
| 255.255.0.0 | 11111111.11111111.00000000.00000000 | /16 |
| 255.255.255.0 | 11111111.11111111.11111111.00000000 | /24 |
| 255.255.255.128 | 11111111.11111111.11111111.10000000 | /25 |
| 255.255.255.192 | 11111111.11111111.11111111.11000000 | /26 |
| 255.255.255.224 | 11111111.11111111.11111111.11100000 | /27 |
| 255.255.255.240 | 11111111.11111111.11111111.11110000 | /28 |
| 255.255.255.248 | 11111111.11111111.11111111.11111000 | /29 |
| 255.255.255.252 | 11111111.11111111.11111111.11111100 | /30 |

Isi tabel ini tidak terbaca di OCR, jadi saya susun ulang dari definisinya.

### 11.1.4 Determining the Network: Logical AND

**Logical AND** dipakai untuk menentukan network address. Hanya **1 AND 1** yang menghasilkan 1.

| Operasi | Hasil |
|---|---|
| 1 AND 1 | **1** |
| 0 AND 1 | 0 |
| 1 AND 0 | 0 |
| 0 AND 0 | 0 |

Dua operasi Boolean lainnya adalah OR dan NOT. Dalam digital logic, 1 = True dan 0 = False.

```
IPv4 host address   192.168.10.10     11000000.10101000.00001010.00001010
Subnet mask         255.255.255.0     11111111.11111111.11111111.00000000
                                      ----------------------------------- AND
Network address     192.168.10.0      11000000.10101000.00001010.00000000
```

Hasilnya memberi tahu host di jaringan mana ia berada.

### 11.1.5 Video: Network, Host and Broadcast Addresses

Video membahas cara menentukan network address, broadcast address, first usable host, dan last usable host. Isi videonya tidak terekam. Materinya ada di 11.1.6.

### 11.1.6 Network, Host, and Broadcast Addresses

Contoh untuk jaringan 192.168.10.0/24:

| Jenis | Alamat | Isi host portion | Bisa dipasang di perangkat? |
|---|---|---|---|
| **Network address** | 192.168.10.0 | **Semua 0** | Tidak |
| **First host** | 192.168.10.1 | Semua 0, bit terakhir 1 | Ya |
| **Last host** | 192.168.10.254 | Semua 1, bit terakhir 0 | Ya |
| **Broadcast address** | 192.168.10.255 | **Semua 1** | Tidak |

Perangkat termasuk anggota sebuah jaringan jika:

1. subnet mask-nya sama dengan network address;
2. network bit-nya sama dengan network address;
3. berada di broadcast domain yang sama dengan host lain di jaringan itu.

### 11.1.7 Activity: ANDing to Determine the Network Address

| | Desimal | Biner |
|---|---|---|
| Host Address | 10.12.184.29 | 00001010.00001100.10111000.00011101 |
| Subnet Mask | 255.255.255.240 | 11111111.11111111.11111111.11110000 |
| **Network Address** | **10.12.184.16** | 00001010.00001100.10111000.00010000 |

Aktivitas ini terekam **Correct**. Baris jawabannya tidak terbaca, jadi saya hitung ulang.

### 11.1.8 Check Your Understanding: IPv4 Address Structure

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Host-A has the IPv4 address and subnet mask 10.5.4.100 255.255.255.0. What is the network address of Host-A? | **10.5.4.0** | /24: tiga octet pertama tetap |
| 2 | Host-A has the IPv4 address and subnet mask 172.16.4.100 255.255.0.0. What is the network address of Host-A? | **172.16.0.0** | /16: dua octet pertama tetap |
| 3 | Host-A has 10.5.4.100 255.255.255.0. Which of the following IPv4 addresses would be on the same network as Host-A? (Choose all that apply) | **10.5.4.99** dan **10.5.4.1** | Harus diawali 10.5.4 |
| 4 | Host-A has 172.16.4.100 255.255.0.0. Which of the following IPv4 addresses would be on the same network as Host-A? (Choose all that apply) | **172.16.4.99** dan **172.16.0.1** | Harus diawali 172.16 |
| 5 | Host-A has 192.168.1.50 255.255.255.0. Which of the following IPv4 addresses would be on the same network as Host-A? (Choose all that apply) | **192.168.1.1** dan **192.168.1.100** | Harus diawali 192.168.1 |

Nilai yang terekam: **100%**.

---

## 11.2 IPv4 Unicast, Broadcast, and Multicast

| Jenis | Pola | Destination IP |
|---|---|---|
| **Unicast** | Satu ke satu | Alamat satu host |
| **Broadcast** | Satu ke semua | Host portion semua 1, atau 255.255.255.255 |
| **Multicast** | Satu ke grup terpilih | 224.0.0.0 sampai 239.255.255.255 |

### 11.2.1 Unicast

- Contoh: 172.16.4.1 mengirim ke 172.16.4.253.
- **Source IP address selalu unicast**, apa pun jenis destination-nya.
- Rentang unicast host address: **1.0.0.1 sampai 223.255.255.255**. Sebagian alamat di dalamnya dicadangkan untuk keperluan khusus.

### 11.2.2 Broadcast

| Jenis | Destination | Keterangan |
|---|---|---|
| **Limited broadcast** | **255.255.255.255** | Untuk semua host di jaringan sendiri |
| **Directed broadcast** | Alamat tertinggi di jaringan, misalnya 192.168.1.255 untuk 192.168.1.0/24 | Untuk semua host di jaringan tertentu |

- Semua perangkat di **broadcast domain** yang sama wajib memproses broadcast packet. Ini memakan sumber daya, jadi broadcast perlu dibatasi.
- **Router tidak meneruskan broadcast** secara default, sehingga router memisahkan broadcast domain.
- **IPv6 tidak punya broadcast.**
- Directed broadcast dari jaringan lain diteruskan seperti unicast biasa. Router yang terhubung langsung ke jaringan tujuan lalu menyebarkannya sebagai broadcast.
- Karena alasan keamanan, directed broadcast **mati secara default sejak Cisco IOS Release 12.0**.

**Tambahan:** teks sumber menyebut perintahnya `no ip directed-broadcasts` di global configuration. Di Cisco IOS, bentuk yang dipakai adalah `no ip directed-broadcast` (tanpa "s") di **interface configuration mode**.

### 11.2.3 Multicast

- Satu packet dikirim ke sekelompok host yang **berlangganan** (*subscribe*) ke multicast group, sehingga trafik berkurang.
- Host penerima disebut **multicast client**. Ia memproses packet ke alamat multicast grupnya dan packet ke alamat unicast-nya sendiri.
- Setiap grup diwakili satu alamat multicast tujuan.
- Contoh: router OSPF saling berkomunikasi lewat **224.0.0.5**. Perangkat tanpa OSPF mengabaikannya.

### 11.2.4 Activity: Unicast, Broadcast, or Multicast

Host di aktivitas: 192.168.100.1 dan .5 (grup 225.5.77.126), 192.168.100.2 dan .4 (grup 237.192.126.17), serta 192.168.100.3.

| Destination yang terekam | Jenis | Penerima |
|---|---|---|
| 192.168.100.5 | Unicast | Hanya 192.168.100.5 |
| 237.192.126.17 | Multicast | Anggota grup: 192.168.100.2 dan 192.168.100.4 |

Keanggotaan grup dibaca dari sisa gambar. Penerimanya saya turunkan dari situ.

---

## 11.3 Types of IPv4 Addresses

### 11.3.1 Public and Private IPv4 Addresses

- **Public IPv4 address** dirutekan secara global antar-router ISP.
- **Private IPv4 address** dipakai untuk host internal. Alamat ini **tidak unik** dan bisa dipakai di jaringan internal mana pun.
- Private address diperkenalkan pertengahan 1990-an karena IPv4 address menipis. Solusi jangka panjangnya adalah **IPv6**.

Blok private address (**RFC 1918**):

| Network Address and Prefix | Rentang |
|---|---|
| **10.0.0.0/8** | 10.0.0.0 sampai 10.255.255.255 |
| **172.16.0.0/12** | 172.16.0.0 sampai **172.31**.255.255 |
| **192.168.0.0/16** | 192.168.0.0 sampai 192.168.255.255 |

### 11.3.2 Routing to the Internet

Private address **tidak bisa dirutekan di internet**. Packet dengan source private harus dibuang (*filtered*) atau diterjemahkan ke alamat publik sebelum dikirim ke ISP.

| Istilah | Penjelasan |
|---|---|
| **NAT** (*Network Address Translation*) | Menerjemahkan private IPv4 ke public IPv4. Biasanya dijalankan router yang menghubungkan jaringan internal ke ISP |
| **Intranet** | Jaringan internal dengan private address |
| **DMZ** (*demilitarized zone*) | Bagian jaringan untuk layanan yang diakses dari internet, misalnya web server. Memakai public address |

IETF **tidak menganggap** private address atau NAT sebagai pengamanan yang efektif.

### 11.3.3 Activity: Pass or Block IPv4 Addresses

Aturannya: alamat **public** = **Pass** ke internet, alamat **private** = **Block**.

### 11.3.4 Special Use IPv4 Addresses

| Jenis | Rentang | Fungsi |
|---|---|---|
| **Loopback** | **127.0.0.0/8** (127.0.0.1 sampai 127.255.255.254) | Host mengirim trafik ke dirinya sendiri, misalnya untuk menguji konfigurasi TCP/IP |
| **Link-local** (**APIPA**, self-assigned) | **169.254.0.0/16** (169.254.0.1 sampai 169.254.255.254) | Dipakai DHCP client Windows saat tidak ada DHCP server |

Semua alamat di blok loopback kembali ke host sendiri. Contohnya, `ping 127.1.1.1` juga dibalas:

```
C:\Users\NetAcad> ping 127.0.0.1
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Packets: Sent = 4, Received = 4, Lost = 0 (0% loss)

C:\Users\NetAcad> ping 127.1.1.1
Reply from 127.1.1.1: bytes=32 time<1ms TTL=128
```

TTL terbaca `123` di OCR. Saya menulis 128, yaitu nilai default Windows.

### 11.3.5 Legacy Classful Addressing

Pada 1981, IPv4 address dibagikan per kelas (**RFC 790**).

| Class | Rentang | Prefix | Jumlah jaringan | Host per jaringan | Porsi alamat |
|---|---|---|---|---|---|
| **A** | 0.0.0.0/8 sampai 127.0.0.0/8 | /8 | 128 | 16,777,214 | 50% |
| **B** | 128.0.0.0/16 sampai 191.255.0.0/16 | /16 | 16,384 | 65,534 | 25% |
| **C** | 192.0.0.0/24 sampai 223.255.255.0/24 | /24 | 2,097,152 | 254 | 12.5% |
| **D** | 224.0.0.0 sampai 239.0.0.0 | | Multicast | | 12.5% (D dan E) |
| **E** | 240.0.0.0 sampai 255.0.0.0 | | Eksperimental | | |

Sistem ini membuang banyak alamat. Pada pertengahan 1990-an classful addressing diganti **classless addressing**, yang membagikan alamat sesuai jumlah yang memang dibutuhkan. Classless addressing dipakai sampai sekarang.

Porsi Class B dan C tidak terbaca utuh di OCR. Angkanya saya hitung dari rentangnya.

### 11.3.6 Assignment of IP Addresses

Public IPv4 address harus **unik**. Urutan pembagiannya: **IANA → RIR → ISP → organisasi atau ISP kecil**. Organisasi juga bisa meminta langsung ke RIR.

| RIR | Wilayah |
|---|---|
| **AfriNIC** | Afrika |
| **APNIC** | Asia/Pasifik |
| **ARIN** | Amerika Utara |
| **LACNIC** | Amerika Latin dan sebagian Karibia |
| **RIPE NCC** | Eropa, Timur Tengah, dan Asia Tengah |

### 11.3.7 Activity: Public or Private IPv4 Address

| Public | Private |
|---|---|
| 192.0.3.15 | 172.16.35.2 |
| 64.104.0.22 | 192.168.3.5 |
| 209.165.201.30 | 192.168.11.5 |
| | 172.16.30.30 |
| | 10.55.3.168 |

`192.0.3.15` menjebak karena diawali 192, padahal yang private hanya **192.168**.x.x.

### 11.3.8 Check Your Understanding: Types of IPv4 Addresses

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which two statements are correct about private IPv4 addresses? (Choose two.) | **Private IPv4 addresses are assigned to devices within an organization's intranet (internal network).** dan **Any organization (home, school, office, company) can use the 10.0.0.0/8 address.** | Router internet tidak meneruskan packet ke private address. 172.99.1.1 di luar rentang 172.16 sampai 172.31 |
| 2 | Which two statements are correct about public IPv4 addresses? (Choose two.) | **Public IPv4 address exhaustion is a reason why there are private IPv4 addresses and why organizations are transitioning to IPv6.** dan **To access a device over the internet, the destination IPv4 address must be a public address.** | 192.168.1.10 adalah private address |
| 3 | Which organization or group of organizations receives IP addresses from IANA and is responsible for allocating these addresses to ISPs and some organizations? | **RIRs** | |

Nilainya tidak terekam. Soal 1 **salah di dua percobaan**: pernyataan tentang intranet sudah benar, tetapi pasangannya keliru. Percobaan pertama memilih *Internet routers will typically forward...*, percobaan kedua memilih *172.99.1.1 is a private IPv4 address*.

---

## 11.4 Network Segmentation

### 11.4.1 Broadcast Domains and Segmentation

Perangkat di Ethernet LAN memakai broadcast untuk **ARP** (mencari MAC address) dan **DHCP** (mencari DHCP server).

| Perangkat | Perlakuan terhadap broadcast |
|---|---|
| **Switch** | Meneruskan ke semua interface **kecuali interface asal** |
| **Router** | **Tidak meneruskan** |

Jadi **setiap interface router terhubung ke satu broadcast domain**, dan broadcast hanya menyebar di dalam domain itu.

### 11.4.2 Problems with Large Broadcast Domains

Broadcast domain besar bisa menghasilkan broadcast berlebihan. Akibatnya:

- **jaringan lambat** karena trafik banyak;
- **perangkat lambat** karena harus memproses setiap broadcast packet.

Solusinya **subnetting**: memperkecil jaringan menjadi broadcast domain yang lebih kecil, yang disebut **subnet**.

| Sebelum | Sesudah |
|---|---|
| LAN 1: 172.16.0.0/16 (400 user) | LAN 1: 172.16.0.0/24 (200 user) |
| | LAN 2: 172.16.1.0/24 (200 user) |

Prefix berubah dari /16 menjadi /24. Inilah dasar subnetting: **memakai host bit untuk membuat subnet tambahan**.

### 11.4.3 Reasons for Segmenting Networks

Alasan melakukan subnetting:

1. Mengurangi trafik dan menaikkan performa jaringan.
2. Memungkinkan security policy, misalnya subnet mana yang boleh saling berkomunikasi.
3. Mengurangi jumlah perangkat yang terdampak broadcast abnormal akibat salah konfigurasi, kerusakan, atau niat jahat.

| Dasar pengelompokan | Contoh |
|---|---|
| **Location** | Lantai 1: 10.0.1.0/24, lantai 2: 10.0.2.0/24, sampai lantai 5: 10.0.5.0/24 |
| **Group or Function** | Administration 10.0.1.0/24, Students 10.0.2.0/24, Human Resources 10.0.3.0/24, Accounting 10.0.4.0/24 |
| **Device Type** | Host 10.0.1.0/24, printer 10.0.2.0/24, dan 10.0.3.0/24 (tidak terbaca jelas, kemungkinan server) |

### 11.4.4 Check Your Understanding: Network Segmentation

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | Which devices will not forward an IPv4 broadcast packet by default? | **Router** | Switch meneruskan broadcast |
| 2 | Which two situations are the result of excessive broadcast traffic? (Choose two.) | **Slow device operations** dan **Slow network operations** | Broadcast tidak melewati router, jadi jaringan sebelah tidak terdampak |

Nilainya tidak terekam. Di soal 1 sorotan terbaca pada *Ethernet switch*. Jika itu yang terpilih, jawabannya **salah**.

---

## 11.5 Subnet an IPv4 Network

### 11.5.1 Subnet on an Octet Boundary

Subnet dibuat dengan **meminjam host bit menjadi network bit**, yaitu memperpanjang subnet mask. Makin banyak bit yang dipinjam, makin **banyak subnet** dan makin **sedikit host per subnet**.

Dua rumus inti:

| Yang dicari | Rumus | n |
|---|---|---|
| **Jumlah subnet** | **2^n** | Bit yang dipinjam |
| **Host per subnet** | **2^n - 2** | Host bit yang tersisa |

Dikurangi 2 karena network address dan broadcast address tidak bisa dipakai host.

Subnetting paling mudah di batas octet:

| Prefix | Subnet Mask | Jumlah host |
|---|---|---|
| /8 | 255.0.0.0 | 16,777,214 |
| /16 | 255.255.0.0 | 65,534 |
| /24 | 255.255.255.0 | 254 |

Contoh 10.0.0.0/8 yang dibagi dengan **/16** (256 subnet, 65,534 host per subnet):

| Subnet | Rentang host | Broadcast |
|---|---|---|
| 10.0.0.0/16 | 10.0.0.1 sampai 10.0.255.254 | 10.0.255.255 |
| 10.1.0.0/16 | 10.1.0.1 sampai 10.1.255.254 | 10.1.255.255 |
| ... | ... | ... |
| 10.255.0.0/16 | 10.255.0.1 sampai 10.255.255.254 | 10.255.255.255 |

Contoh 10.0.0.0/8 yang dibagi dengan **/24** (65,536 subnet, 254 host per subnet):

| Subnet | Rentang host | Broadcast |
|---|---|---|
| 10.0.0.0/24 | 10.0.0.1 sampai 10.0.0.254 | 10.0.0.255 |
| 10.0.1.0/24 | 10.0.1.1 sampai 10.0.1.254 | 10.0.1.255 |
| ... | ... | ... |
| 10.0.255.0/24 | 10.0.255.1 sampai 10.0.255.254 | 10.0.255.255 |
| 10.1.0.0/24 | 10.1.0.1 sampai 10.1.0.254 | 10.1.0.255 |
| ... | ... | ... |
| 10.255.255.0/24 | 10.255.255.1 sampai 10.255.255.254 | 10.255.255.255 |

### 11.5.2 Subnet within an Octet Boundary

Enam cara membagi jaringan /24:

| Prefix | Subnet Mask | Octet ke-4 | Bit dipinjam | Jumlah subnet | Host per subnet |
|---|---|---|---|---|---|
| /25 | 255.255.255.128 | 10000000 | 1 | 2 | 126 |
| /26 | 255.255.255.192 | 11000000 | 2 | 4 | 62 |
| /27 | 255.255.255.224 | 11100000 | 3 | 8 | 30 |
| /28 | 255.255.255.240 | 11110000 | 4 | 16 | 14 |
| /29 | 255.255.255.248 | 11111000 | 5 | 32 | 6 |
| /30 | 255.255.255.252 | 11111100 | 6 | 64 | 2 |

Setiap bit yang dipinjam **menggandakan** jumlah subnet.

**Tambahan: magic number**

**Magic number = 256 - nilai octet mask yang bukan 255 atau 0.** Angka ini adalah jarak antar-subnet.

Contoh 192.168.1.0/26: octet mask 192, magic number = 256 - 192 = **64**.

| Subnet | Host pertama | Host terakhir | Broadcast |
|---|---|---|---|
| 192.168.1.0 | .1 | .62 | .63 |
| 192.168.1.64 | .65 | .126 | .127 |
| 192.168.1.128 | .129 | .190 | .191 |
| 192.168.1.192 | .193 | .254 | .255 |

Broadcast = subnet berikutnya dikurangi 1. Host terakhir = broadcast dikurangi 1.

### 11.5.3 Video: The Subnet Mask

Video menunjukkan proses subnetting. Isinya tidak terekam. Bagian 11.5.4 juga tidak ada di OCR.

### 11.5.5 Packet Tracer: Subnet an IPv4 Network

- Part 1: Design an IPv4 Network Subnetting Scheme.
- Part 2: Configure the Devices.
- Part 3: Test and Troubleshoot the Network.

Kamu membagi Customer network menjadi beberapa subnet sesuai jumlah host dan rencana pertumbuhan, mengisi tabel alamat, mengonfigurasi PC, switch, dan router, lalu menguji dengan `ping`. Isi tabel alamatnya tidak terbaca di OCR.

---

## 11.6 Subnet a /16 and a /8 Prefix

### 11.6.1 Create Subnets with a Slash 16 Prefix

Jaringan /16 punya **16 host bit**, sehingga cocok jika dibutuhkan banyak subnet. Yang bisa dipinjam maksimal 14 bit, karena minimal 2 host bit harus tersisa.

| Prefix | Subnet Mask | Jumlah subnet | Host per subnet |
|---|---|---|---|
| /17 | 255.255.128.0 | 2 | 32,766 |
| /18 | 255.255.192.0 | 4 | 16,382 |
| /19 | 255.255.224.0 | 8 | 8,190 |
| /20 | 255.255.240.0 | 16 | 4,094 |
| /21 | 255.255.248.0 | 32 | 2,046 |
| /22 | 255.255.252.0 | 64 | 1,022 |
| /23 | 255.255.254.0 | 128 | 510 |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 512 | 126 |
| /26 | 255.255.255.192 | 1,024 | 62 |
| /27 | 255.255.255.224 | 2,048 | 30 |
| /28 | 255.255.255.240 | 4,096 | 14 |
| /29 | 255.255.255.248 | 8,192 | 6 |
| /30 | 255.255.255.252 | 16,384 | 2 |

Tabel ini tidak perlu dihafal, tetapi pahami cara menghitung angkanya.

### 11.6.2 Create 100 Subnets with a Slash 16 Prefix

Kebutuhan: minimal **100 subnet** dari 172.16.0.0/16. Bit dipinjam mulai dari **octet ketiga, dari kiri ke kanan**.

1. Cari n terkecil dengan 2^n ≥ 100. 2^6 = 64 kurang, **2^7 = 128** cukup. Pinjam **7 bit**.
2. Prefix baru: 16 + 7 = **/23**. Mask: **255.255.254.0**.
3. Sisa host bit: 32 - 23 = 9. Host per subnet: 2^9 - 2 = **510**.
4. Subnet: 172.16.**0**.0/23, 172.16.**2**.0/23, 172.16.**4**.0/23, sampai 172.16.**254**.0/23.

Rentang subnet pertama (172.16.0.0/23):

| Network | First host | Last host | Broadcast |
|---|---|---|---|
| 172.16.0.0 | 172.16.0.1 | 172.16.1.254 | 172.16.1.255 |

### 11.6.3 Create 1000 Subnets with a Slash 8 Prefix

Kebutuhan: ISP kecil butuh **1000 subnet** dari 10.0.0.0/8 (24 host bit).

1. **2^10 = 1024** cukup. Pinjam **10 bit**: 8 bit dari octet kedua dan 2 bit dari octet ketiga.
2. Prefix baru: 8 + 10 = **/18**. Mask: **255.255.192.0**.
3. Sisa host bit: 14. Host per subnet: 2^14 - 2 = **16,382**.
4. Subnet: 10.0.0.0/18, 10.0.64.0/18, 10.0.128.0/18, 10.0.192.0/18, 10.1.0.0/18, sampai 10.255.192.0/18.

Rentang subnet pertama (10.0.0.0/18):

| Network | First host | Last host | Broadcast |
|---|---|---|---|
| 10.0.0.0 | 10.0.0.1 | 10.0.63.254 | 10.0.63.255 |

### 11.6.4 Video: Subnet Across Multiple Octets

Video menjelaskan cara memakai **magic number** lintas octet. Isinya tidak terekam. Lihat tambahan di 11.5.2.

### 11.6.5 Activity: Calculate the Subnet Mask

Contoh yang terekam: 255.255.255.224 = `11111111.11111111.11111111.11100000` = **/27**.

### 11.6.6 Lab: Calculate IPv4 Subnets

- Part 1: Determine IPv4 Address Subnetting.
- Part 2: Calculate IPv4 Address Subnetting.

**Problem 1** (satu-satunya soal yang terekam): host 192.168.200.139, mask asli 255.255.255.0, mask baru 255.255.255.224.

**Tambahan: hasil hitungan saya**

| Yang dicari | Jawaban |
|---|---|
| Jumlah subnet bit | 3 |
| Jumlah subnet | 8 |
| Host bit per subnet | 5 |
| Host per subnet | 30 |
| Network address subnet ini | 192.168.200.128 |
| First host | 192.168.200.129 |
| Last host | 192.168.200.158 |
| Broadcast | 192.168.200.159 |

---

## 11.7 Subnet to Meet Requirements

### 11.7.1 Subnet Private versus Public IPv4 Address Space

| | Intranet | DMZ |
|---|---|---|
| Alamat | **Private** | **Public** |
| Ketersediaan | Longgar. 10.0.0.0/8 punya 24 host bit, lebih dari 16 juta host | Sangat terbatas |
| Cara subnetting | Mudah, bisa di batas octet (/16 atau /24) | Harus hemat, memakai mask berbeda-beda (**VLSM**) |

- Butuh kurang dari 200 subnet: 10.0.0.0/8 dengan /16 sudah cukup (256 subnet).
- Butuh lebih dari 256 subnet: pakai /24 (65,536 subnet, 254 host). Prefix lain seperti /12, /18, atau /20 juga bisa.
- Sejak 2011, **IANA dan empat dari lima RIR** kehabisan IPv4 address.

### 11.7.2 Minimize Unused Host IPv4 Addresses and Maximize Subnets

Dua pertimbangan saat merencanakan subnet:

1. **Jumlah host** yang dibutuhkan setiap jaringan.
2. **Jumlah subnet** yang dibutuhkan.

Keduanya **berbanding terbalik**. Jumlah host di **subnet terbesar** menentukan berapa host bit yang harus disisakan. Skema juga harus memberi ruang untuk pertumbuhan host dan subnet. Tabel /25 sampai /30 sama dengan 11.5.2.

### 11.7.3 Example: Efficient IPv4 Subnetting

Kantor pusat mendapat **172.16.0.0/22** dari ISP (10 host bit, 2^10 - 2 = 1,022 host). Alamat ini sebenarnya private dan hanya dipakai sebagai contoh pengganti alamat publik.

Kebutuhan: 5 lokasi dan 5 koneksi internet, jadi **10 subnet**. Subnet terbesar butuh **40 alamat**.

1. Host: 2^5 - 2 = 30 kurang, **2^6 - 2 = 62** cukup. Sisakan **6 host bit**.
2. Bit yang dipinjam: 10 - 6 = **4** (dua dari octet ketiga, dua dari octet keempat).
3. Jumlah subnet: 2^4 = **16**, cukup untuk 10 dengan sisa untuk pertumbuhan.
4. Prefix baru: 22 + 4 = **/26**, mask **255.255.255.192**.

| Subnet | Alamat | Dipakai untuk |
|---|---|---|
| 0 | 172.16.0.0/26 | Corporate HQ (40 alamat) |
| 1 | 172.16.0.64/26 | HQ ke ISP |
| 2 | 172.16.0.128/26 | Branch 1 (25 alamat) |
| 3 | 172.16.0.192/26 | Branch 1 ke ISP |
| 4 | 172.16.1.0/26 | Branch 2 (30 alamat) |
| 5 | 172.16.1.64/26 | Branch 2 ke ISP |
| 6 | 172.16.1.128/26 | Branch 3 (10 alamat) |
| 7 | 172.16.1.192/26 | Branch 3 ke ISP |
| 8 | 172.16.2.0/26 | Branch 4 (15 alamat) |
| 9 | 172.16.2.64/26 | Branch 4 ke ISP |
| 10 sampai 15 | 172.16.2.128/26 sampai 172.16.3.192/26 | Cadangan |

Daftar alamatnya terbaca di OCR, tetapi pasangan alamat dengan lokasinya saya simpulkan dari urutan gambar.

### 11.7.4 Activity: Determine the Number of Bits to Borrow

| Host dibutuhkan | Subnet mask | Prefix | Host tersedia |
|---|---|---|---|
| 10 | 255.255.255.240 | /28 | 14 |
| 25 | 255.255.255.224 | /27 | 30 |
| 75 | 255.255.255.128 | /25 | 126 |
| 250 | 255.255.255.0 | /24 | 254 |
| 500 | 255.255.254.0 | /23 | 510 |
| 1000 | 255.255.252.0 | /22 | 1,022 |

### 11.7.5 Packet Tracer: Subnetting Scenario

- Part 1: Design an IP Addressing Scheme.
- Part 2: Assign IP Addresses to Network Devices and Verify Connectivity.

Jaringan yang dibagi: **192.168.100.0/24**. Setiap LAN butuh minimal **25 alamat**, termasuk switch dan router. Sambungan R1 ke R2 butuh satu alamat di tiap ujung.

**Tambahan:** 25 alamat butuh 5 host bit (30 host), jadi pakai **/27**. Hasilnya 8 subnet dengan jarak 32: .0, .32, .64, .96, .128, .160, .192, dan .224. Tabel alamatnya tidak terbaca di OCR, jadi ikuti instruksi di file aslinya untuk pembagian per LAN.

---

## 11.8 Variable Length Subnet Masking (VLSM)

### 11.8.1 Video: VLSM Basics

Subnetting biasa membuat semua subnet berukuran sama, padahal kebutuhannya tidak sama. **VLSM** dikembangkan untuk mengatasi pemborosan ini. Isi video 11.8.1 tidak terekam, dan bagian 11.8.2 tidak ada di OCR.

### 11.8.3 IPv4 Address Conservation

Contoh: 192.168.20.0/24 untuk **7 subnet**, yaitu 4 LAN dan 3 sambungan antar-router.

| Jaringan | Host |
|---|---|
| Building A | 25 |
| Building B | 20 |
| Building C | 15 |
| Building D | 28 |
| R1-R2, R2-R3, R3-R4 | 2 per sambungan |

Dengan subnetting biasa, pinjam 3 bit: **/27**, 8 subnet, 30 host per subnet.

| Subnet | Alamat | Dipakai untuk |
|---|---|---|
| 0 sampai 3 | 192.168.20.0, .32, .64, .96 | LAN Building A sampai D |
| 4 sampai 6 | 192.168.20.128, .160, .192 | Tiga sambungan WAN |
| 7 | 192.168.20.224 | Tidak dipakai |

Masalahnya: tiap sambungan WAN hanya butuh 2 alamat dari 30. Yang terbuang 28 × 3 = **84 alamat**.

### 11.8.4 VLSM

**VLSM = subnetting a subnet**, yaitu membagi subnet menjadi subnet yang lebih kecil. Panjang mask berbeda-beda sesuai bit yang dipinjam.

| | Traditional subnetting | VLSM |
|---|---|---|
| Ukuran subnet | Sama semua | Berbeda sesuai kebutuhan |
| Subnet mask | Satu mask untuk semua | Bervariasi |

Contoh yang sama dengan VLSM: subnet 0 sampai 3 (/27) untuk LAN, lalu **subnet 7 (192.168.20.224/27) dibagi lagi menjadi /30**. Pinjam 3 bit lagi, sisa 2 host bit, jadi 2^2 - 2 = 2 host per subnet.

| Subnet 7 dibagi menjadi | Dipakai untuk |
|---|---|
| 192.168.20.224/30 | R1-R2 |
| 192.168.20.228/30 | R2-R3 |
| 192.168.20.232/30 | R3-R4 |
| 192.168.20.236/30, .240/30, .244/30, .248/30, .252/30 | Cadangan |

Hasilnya, subnet 4, 5, dan 6 (/27) bebas untuk jaringan baru, ditambah lima subnet /30 cadangan.

> **Aturan VLSM:** selalu mulai dari subnet dengan **host terbanyak**, lanjut sampai yang **terkecil**.

### 11.8.5 VLSM Topology Address Assignment

| Jaringan | Network Address | Rentang host | Default Gateway |
|---|---|---|---|
| Building A | 192.168.20.0/27 | 192.168.20.1 sampai .30 | 192.168.20.1 |
| Building B | 192.168.20.32/27 | 192.168.20.33 sampai .62 | 192.168.20.33 |
| Building C | 192.168.20.64/27 | 192.168.20.65 sampai .94 | 192.168.20.65 |
| Building D | 192.168.20.96/27 | 192.168.20.97 sampai .126 | 192.168.20.97 |
| R1-R2 | 192.168.20.224/30 | 192.168.20.225 sampai .226 | |
| R2-R3 | 192.168.20.228/30 | 192.168.20.229 sampai .230 | |
| R3-R4 | 192.168.20.232/30 | 192.168.20.233 sampai .234 | |

Alamat host **pertama** di setiap subnet LAN dipasang di interface LAN router dan menjadi default gateway host.

### 11.8.6 Activity: VLSM Practice

Jaringan: 192.168.5.0/24.

**Table 1: 50 user per subnet**

| Pertanyaan | Jawaban |
|---|---|
| New subnet mask | **255.255.255.192** |
| Prefix notation | **/26** |
| First full subnet range | **192.168.5.0 sampai 192.168.5.63** |
| Second full subnet range | **192.168.5.64 sampai 192.168.5.127** |
| Last full subnet range | **192.168.5.192 sampai 192.168.5.255** |

**Table 2: subnet kedua dibagi lagi untuk 20 user per subnet**

| Pertanyaan | Jawaban |
|---|---|
| Second full subnet range (/26) from Table 1 | **192.168.5.64 sampai 192.168.5.127** |
| New VLSM subnet mask | **255.255.255.224** |
| VLSM prefix notation | **/27** |
| First full VLSM subnet range | **192.168.5.64 sampai 192.168.5.95** |
| Last full VLSM subnet range | **192.168.5.96 sampai 192.168.5.127** |

OCR merekam semua pilihan tanpa tanda jawaban, jadi pasangannya saya hitung sendiri.

---

## 11.9 Structured Design

### 11.9.1 IPv4 Network Address Planning

Buat **skema alamat untuk seluruh jaringan** sebelum mulai subnetting. Yang perlu diketahui:

- jumlah subnet dan jumlah host per subnet;
- perangkat di setiap subnet;
- bagian yang memakai private address dan public address;
- cara pemberian alamat: host mana yang **static**, mana yang lewat **DHCP**.

| Area | Penghematan alamat |
|---|---|
| **DMZ** (public) | Biasanya **perlu**, umumnya memakai VLSM |
| **Intranet** (private) | Biasanya longgar |

Perencanaan alamat juga mencegah **alamat ganda** dan memudahkan pemantauan untuk performa dan keamanan. Bagi organisasi yang sangat besar dan ISP, private IPv4 pun bisa tidak cukup. Ini alasan lain untuk beralih ke IPv6.

### 11.9.2 Device Address Assignment

| Perangkat | Cara pemberian alamat |
|---|---|
| **End user clients** | Dinamis lewat **DHCP**. Alamat dipinjam (*lease*) untuk waktu tertentu dan bisa dipakai ulang. Mengurangi beban staf dan salah ketik. Di IPv6 memakai DHCPv6 atau SLAAC |
| **Servers and peripherals** | **Static** dan mudah ditebak, dengan pola nomor yang konsisten |
| **Servers accessible from the internet** | Harus punya **public IPv4 address**, umumnya diakses lewat NAT. Server internal untuk pengguna jarak jauh biasanya diakses lewat **VPN** |
| **Intermediary devices** | **Static**, untuk manajemen, pemantauan, dan keamanan |
| **Gateway** (router, firewall) | Alamat di setiap interface, biasanya alamat **terendah atau tertinggi** di jaringan |

Jika skema subnet diubah, DHCP server harus dikonfigurasi ulang dan client harus memperbarui alamatnya. Pola alamat yang tetap per jenis perangkat memudahkan penambahan perangkat, penyaringan trafik, dan dokumentasi.

### 11.9.3 Packet Tracer: VLSM Design and Implementation Practice

Kamu merancang skema VLSM dari satu jaringan /24, memberi alamat ke perangkat, mengonfigurasi, dan menguji konektivitas. Instruksi rincinya tidak terekam.

---

## 11.10 Module Practice and Quiz

### 11.10.1 Packet Tracer: Design and Implement a VLSM Addressing Scheme

- Design a VLSM IP addressing scheme given requirements.
- Configure addressing on network devices and hosts.
- Verify IP connectivity.
- Troubleshoot connectivity issues as required.

Tabel alamat dan kebutuhannya tidak terbaca di OCR.

### 11.10.2 Lab: Design and Implement a VLSM Addressing Scheme

- Part 1: Examine Network Requirements.
- Part 2: Design the VLSM Address Scheme.
- Part 3: Cable and Configure the IPv4 Network.

Jaringan: **192.168.33.128/25** (128 alamat).

**Tambahan: skema VLSM hasil hitungan saya**, urut dari kebutuhan terbesar:

| Subnet | Host dibutuhkan | Network / Prefix | First host | Last host | Broadcast |
|---|---|---|---|---|---|
| BR1 LAN | 40 | 192.168.33.128/26 | .129 | .190 | .191 |
| BR2 LAN | 25 | 192.168.33.192/27 | .193 | .222 | .223 |
| BR2 IoT LAN (Future) | 5 | 192.168.33.224/29 | .225 | .230 | .231 |
| BR2 CCTV LAN (Future) | 4 | 192.168.33.232/29 | .233 | .238 | .239 |
| BR2 HVAC C2LAN (Future) | 4 | 192.168.33.240/29 | .241 | .246 | .247 |
| BR1-BR2 Link | 2 | 192.168.33.248/30 | .249 | .250 | .251 |

Sisa alamat: 192.168.33.252/30. LAN bertanda *Future* hanya perlu dialokasikan alamatnya, interface-nya belum dikonfigurasi.

### 11.10.3 What did I learn in this module?

- **Struktur IPv4:** 32 bit, terdiri dari network portion dan host portion. Subnet mask atau prefix length menandai batasnya. Network address dicari dengan logical AND.
- **Unicast, broadcast, multicast:** satu ke satu, satu ke semua, satu ke grup (224.0.0.0 sampai 239.255.255.255).
- **Jenis alamat:** public dirutekan global, private tidak. Ada juga loopback dan link-local (APIPA). Alamat dikelola IANA, lalu RIR.
- **Segmentasi:** router memisahkan broadcast domain. Subnetting mengurangi trafik dan menaikkan performa.
- **Subnetting:** pinjam host bit dari kiri ke kanan. Subnet bertambah, host per subnet berkurang.
- **Kebutuhan nyata:** intranet memakai private address, DMZ memakai public address yang harus dihemat.
- **VLSM:** subnetting a subnet, mulai dari kebutuhan host terbesar. Subnet harus dimulai di batas bit yang tepat.
- **Desain terstruktur:** pelajari kebutuhan jaringan dulu, lalu tentukan pola alamat per jenis perangkat.

### Kunci Jawaban Module Quiz (11.10.4)

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | What is the prefix length notation for the subnet mask 255.255.255.224? | **/27** | 24 bit + 3 bit (224 = 11100000) |
| 2 | How many valid host addresses are available on an IPv4 subnet that is configured with a /26 mask? | **62** | 32 - 26 = 6 host bit, 2^6 - 2 |
| 3 | Which subnet mask would be used if 5 host bits are available? | **255.255.255.224** | 32 - 5 = /27 |
| 4 | A network administrator subnets the 192.168.10.0/24 network into subnets with /26 masks. How many equal-sized subnets are created? | **4** | Pinjam 2 bit, 2^2 |
| 5 | What subnet mask is represented by the slash notation /20? | **255.255.240.0** | 16 + 4 bit, 11110000 = 240 |
| 6 | Which statement is true about variable-length subnet masking? | **The size of each subnet may be different, depending on requirements.** | Subnet bisa dibagi berkali-kali, dan bit tetap dipinjam |
| 7 | Why does a Layer 3 device perform the ANDing process on a destination IP address and subnet mask? | **To identify the network address of the destination network** | |
| 8 | How many usable IP addresses are available on the 192.168.1.0/27 network? | **30** | 5 host bit, 2^5 - 2 |
| 9 | Which subnet mask would be used if exactly 4 host bits are available? | **255.255.255.240** | 32 - 4 = /28 |
| 10 | Which two parts are components of an IPv4 address? (Choose two.) | **Network portion** dan **Host portion** | |
| 11 | If a network device has a mask of /26, how many IP addresses are available for hosts on this network? | **62** | 2^6 - 2. Pilihan 64 lupa dikurangi 2 |
| 12 | What does the IP address 172.17.4.250/24 represent? | **Host address** | Network address .0, broadcast .255. Alamat .250 ada di antaranya |
| 13 | If a network device has a mask of /28, how many IP addresses are available for hosts on this network? | **14** | 2^4 - 2 |
| 14 | What is the purpose of the subnet mask in conjunction with an IP address? | **To determine the subnet to which the host belongs** | Yang unik untuk host adalah IP address |
| 15 | A network administrator is variably subnetting a network. The smallest subnet has a mask of 255.255.255.224. How many usable host addresses will this subnet provide? | **30** | /27, 2^5 - 2 |

Nilai yang terekam: **53%** (8 dari 15). **Belum lulus**, batas lulus 70% (minimal 11 benar). Kuis ini bisa diulang tanpa batas.

OCR tidak merekam pilihanmu, jadi soal yang salah hanya bisa dilihat di **Review Assessment**. Sepuluh dari 15 soal (1, 2, 3, 4, 5, 8, 9, 11, 13, dan 15) adalah hitungan mask dan host, jadi latih bagian itu lebih dulu.

---

## Poin Kunci untuk Ujian

1. IPv4 address = **32 bit**, terdiri dari **network portion** dan **host portion**. Subnet mask menandai batasnya.
2. **Prefix length** = jumlah bit 1 di subnet mask.
3. **Network address** = IP AND subnet mask. Host bit semua **0**. **Broadcast address** = host bit semua **1**. Keduanya tidak bisa dipasang di host.
4. **Jumlah subnet = 2^(bit dipinjam)**. **Host per subnet = 2^(sisa host bit) - 2**.
5. Nilai octet mask: **128, 192, 224, 240, 248, 252, 254, 255** untuk 1 sampai 8 bit.
6. Host per prefix: **/24 = 254, /25 = 126, /26 = 62, /27 = 30, /28 = 14, /29 = 6, /30 = 2**.
7. **Magic number = 256 - octet mask**, yaitu jarak antar-subnet.
8. Source IP address selalu **unicast**. Multicast: **224.0.0.0 sampai 239.255.255.255**.
9. **Limited broadcast** = 255.255.255.255. **Directed broadcast** = alamat terakhir di jaringan.
10. **Router tidak meneruskan broadcast**, switch meneruskan. Setiap interface router = satu broadcast domain.
11. Private address (**RFC 1918**): **10.0.0.0/8**, **172.16.0.0/12** (sampai 172.31), **192.168.0.0/16**. Tidak bisa dirutekan di internet dan perlu **NAT**.
12. **Loopback = 127.0.0.0/8**. **Link-local (APIPA) = 169.254.0.0/16**, muncul saat DHCP server tidak ada.
13. Class A = /8, B = /16, C = /24, D = multicast, E = eksperimental. Sekarang dipakai **classless addressing**.
14. Pembagian alamat: **IANA → RIR → ISP**. Lima RIR: AfriNIC, APNIC, ARIN, LACNIC, RIPE NCC.
15. Broadcast berlebihan menyebabkan **jaringan lambat** dan **perangkat lambat**. Solusinya subnetting.
16. 100 subnet dari /16: pinjam **7 bit**, /23. 1000 subnet dari /8: pinjam **10 bit**, /18.
17. **VLSM = subnetting a subnet**. Mulai dari kebutuhan **host terbesar**. Sambungan antar-router memakai **/30**.
18. **DMZ = public address**, perlu dihemat. **Intranet = private address**.
19. Client memakai **DHCP**. Server, printer, dan perangkat jaringan memakai alamat **static**.
