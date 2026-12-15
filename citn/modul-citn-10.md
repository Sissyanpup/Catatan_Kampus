# Rangkuman Modul 10: Basic Router Configuration (Cisco ITN)

Sumber: catatan OCR `modul.md` (diambil 15 Desember 2026). Istilah teknis memakai istilah asli Cisco dalam bahasa Inggris. Catatan bertanda **Tambahan** tidak berasal dari OCR.

**Module Objective:** Implement initial settings on a router and end devices.

| Topic | Topic Objective |
|---|---|
| 10.1 Configure Initial Router Settings | Mengonfigurasi pengaturan awal router Cisco IOS |
| 10.2 Configure Interfaces | Mengonfigurasi dua interface aktif di router Cisco IOS |
| 10.3 Configure the Default Gateway | Mengonfigurasi perangkat agar memakai default gateway |

---

## 10.0 Introduction

Routing packet mirip lari estafet. Jika pelari pertama tidak tahu di mana pelari kedua, atau tongkatnya jatuh, tim itu kalah. Router memakai **routing table** untuk meneruskan packet dari jaringan lokal ke jaringan lain, tetapi router **tidak bisa membuat routing table atau meneruskan packet sebelum dikonfigurasi**.

Modul ini berisi latihan Syntax Checker dan Packet Tracer.

---

## 10.1 Configure Initial Router Settings

### 10.1.1 Basic Router Configuration Steps

| No | Tugas | Perintah |
|---|---|---|
| 1 | Configure the device name | `hostname hostname` |
| 2 | Secure privileged EXEC mode | `enable secret password` |
| 3 | Secure user EXEC mode | `line console 0`, `password password`, `login` |
| 4 | Secure remote Telnet/SSH access | `line vty 0 4`, `password password`, `login`, `transport input {ssh \| telnet}` |
| 5 | Secure all passwords in the config file | `service password-encryption` |
| 6 | Provide legal notification | `banner motd delimiter message delimiter` |
| 7 | Save the configuration | `end`, lalu `copy running-config startup-config` |

Urutan lengkap dengan prompt-nya:

```
Router(config)# hostname hostname
Router(config)# enable secret password
Router(config)# line console 0
Router(config-line)# password password
Router(config-line)# login
Router(config-line)# line vty 0 4
Router(config-line)# password password
Router(config-line)# login
Router(config-line)# transport input {ssh | telnet}
Router(config-line)# exit
Router(config)# service password-encryption
Router(config)# banner motd delimiter message delimiter
Router(config)# end
Router# copy running-config startup-config
```

### 10.1.2 Basic Router Configuration Example

Topologi contoh, yang juga dipakai di 10.2:

```
192.168.10.0/24              209.165.200.224/30              10.1.1.0/24
PC1 ------- G0/0/0 [R1] G0/0/1 ------------------ [R2] ------------- PC2
.10         .1          .225                 .226      .1            .10

2001:db8:acad:10::/64        2001:db8:feed:224::/64          2001:db8:cafe:1::/64
PC1 ::10, R1 ::1             R1 ::1, R2 ::2                  R2 ::1, PC2 ::10
```

**1. Nama perangkat.** Prompt langsung berubah menjadi hostname baru.

```
Router> enable
Router# configure terminal
Enter configuration commands, one per line. End with CNTL/Z.
Router(config)# hostname R1
R1(config)#
```

**2. Akses router.** Semua akses harus diamankan. **Privileged EXEC mode** paling penting karena memberi akses penuh ke perangkat dan konfigurasinya. Perintah berikut mengamankan privileged EXEC dan user EXEC, mengaktifkan akses remote Telnet dan SSH, lalu mengenkripsi semua password plaintext (user EXEC dan VTY).

```
R1(config)# enable secret class
R1(config)# line console 0
R1(config-line)# password cisco
R1(config-line)# login
R1(config-line)# exit
R1(config)# line vty 0 4
R1(config-line)# password cisco
R1(config-line)# login
R1(config-line)# transport input ssh telnet
R1(config-line)# exit
R1(config)# service password-encryption
```

**3. Legal notification.** Banner memperingatkan bahwa perangkat hanya boleh diakses pengguna yang berizin.

```
R1(config)# banner motd #
Enter TEXT message. End with a new line and the #
***********************************************
WARNING: Unauthorized access is prohibited!
***********************************************
#
R1(config)#
```

**4. Simpan konfigurasi.** Jika router mati sebelum konfigurasi disimpan, semua perintah tadi hilang. Perintah ini menyimpannya ke **NVRAM**.

```
R1# copy running-config startup-config
Destination filename [startup-config]?
Building configuration...
[OK]
R1#
```

**Tambahan: perbedaan perintah password**

| Perintah | Yang dilindungi | Penyimpanan |
|---|---|---|
| `enable password` | Privileged EXEC | Plaintext |
| `enable secret` | Privileged EXEC | **Hash**. Dipakai jika keduanya ada |
| `password` di line mode | Console atau VTY | Plaintext |
| `service password-encryption` | Password plaintext di file konfigurasi | Enkripsi lemah (type 7) |

**Tambahan:** `transport input ssh` hanya mengizinkan protokolnya. Agar SSH benar-benar jalan, router juga butuh domain name, RSA key, dan akun user lokal.

### 10.1.3 Syntax Checker: Configure Initial Router Settings

Jawaban lengkap:

```
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# enable secret class
R1(config)# line console 0
R1(config-line)# password cisco
R1(config-line)# login
R1(config-line)# exit
R1(config)# line vty 0 4
R1(config-line)# password cisco
R1(config-line)# login
R1(config-line)# transport input ssh telnet
R1(config-line)# exit
R1(config)# service password-encryption
R1(config)# banner motd #Authorized Access Only!#
R1(config)# exit
R1#
```

Percobaan yang ditolak dengan pesan "You must enter the exact and full command":

| Yang diketik | Yang benar | Sebab |
|---|---|---|
| `en` | `enable` | Syntax Checker menolak singkatan. Router asli menerimanya |
| `hostname R1` di `Router#` | `configure terminal` dulu | `hostname` hanya ada di global configuration mode |
| `configuration terminal` | `configure terminal` | Salah nama perintah |
| `password class` | `enable secret class` | `password` adalah perintah line mode |
| `enable password class` | `enable secret class` | Yang diminta adalah *secret* password |

### 10.1.4 Packet Tracer: Configure Initial Router Settings

Kamu melakukan konfigurasi dasar router:

- mengamankan akses CLI dan console port dengan password terenkripsi dan plaintext;
- membuat banner untuk pengguna yang login, termasuk peringatan bagi yang tidak berizin;
- memeriksa dan menyimpan running configuration.

Langkah rincinya tidak terekam di OCR.

---

## 10.2 Configure Interfaces

### 10.2.1 Configure Router Interfaces

Router **tidak bisa dijangkau end device sebelum interface-nya dikonfigurasi**. Contoh: Cisco ISR 4321 punya dua interface Gigabit Ethernet, yaitu **GigabitEthernet 0/0/0 (G0/0/0)** dan **GigabitEthernet 0/0/1 (G0/0/1)**.

Caranya mirip dengan mengonfigurasi management SVI di switch:

```
Router(config)# interface type-and-number
Router(config-if)# description description-text
Router(config-if)# ip address ipv4-address subnet-mask
Router(config-if)# ipv6 address ipv6-address/prefix-length
Router(config-if)# no shutdown
```

| Perintah | Keterangan |
|---|---|
| `description` | Tidak wajib, tetapi membantu troubleshooting, misalnya untuk mencatat kontak ISP. Maksimal **240 karakter** |
| `no shutdown` | Mengaktifkan interface, seperti menyalakan dayanya |

- Interface juga harus **tersambung ke perangkat lain** (switch atau router) agar physical layer aktif.
- Saat interface aktif, muncul pesan informasi yang mengonfirmasi link.
- Pada sambungan antar-router tanpa switch, **kedua interface** yang terhubung harus dikonfigurasi dan diaktifkan.

### 10.2.2 Configure Router Interfaces Example

Mengaktifkan interface R1 yang terhubung langsung (topologi di 10.1.2):

```
R1> enable
R1# configure terminal
Enter configuration commands, one per line. End with CNTL/Z.
R1(config)# interface gigabitEthernet 0/0/0
R1(config-if)# description Link to LAN
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# ipv6 address 2001:db8:acad:10::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
*Aug  1 01:43:53.435: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/0, changed state to down
*Aug  1 01:43:56.447: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/0, changed state to up
*Aug  1 01:43:57.447: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to up
R1(config)# interface gigabitEthernet 0/0/1
R1(config-if)# description Link to R2
R1(config-if)# ip address 209.165.200.225 255.255.255.252
R1(config-if)# ipv6 address 2001:db8:feed:224::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
*Aug  1 01:46:29.170: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/1, changed state to down
*Aug  1 01:46:32.171: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/1, changed state to up
*Aug  1 01:46:33.171: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/1, changed state to up
R1(config)#
```

Pesan itu memberi tahu bahwa G0/0/0 dan G0/0/1 sudah aktif.

### 10.2.3 Verify Interface Configuration

Dua perintah yang paling berguna adalah **`show ip interface brief`** dan **`show ipv6 interface brief`**.

```
R1# show ip interface brief
Interface              IP-Address       OK?  Method  Status                 Protocol
GigabitEthernet0/0/0   192.168.10.1     YES  manual  up                     up
GigabitEthernet0/0/1   209.165.200.225  YES  manual  up                     up
Vlan1                  unassigned       YES  unset   administratively down  down

R1# show ipv6 interface brief
GigabitEthernet0/0/0       [up/up]
    FE80::201:C9FF:FE89:4501
    2001:DB8:ACAD:10::1
GigabitEthernet0/0/1       [up/up]
    FE80::201:C9FF:FE89:4502
    2001:DB8:FEED:224::1
Vlan1                      [administratively down/down]
    unassigned
R1#
```

**Tambahan: cara membaca Status dan Protocol**

| Status / Protocol | Arti yang paling umum |
|---|---|
| up / up | Interface bekerja |
| administratively down / down | Belum diberi `no shutdown` |
| down / down | Masalah kabel, atau perangkat di ujung lain mati |
| up / down | Masalah Layer 2, misalnya encapsulation tidak cocok |

### 10.2.4 Configuration Verification Commands

| Perintah | Fungsi |
|---|---|
| `show ip interface brief`, `show ipv6 interface brief` | Semua interface, IP address, dan statusnya. Interface yang dikonfigurasi dan tersambung harus **up** dan **up**. Selain itu berarti ada masalah konfigurasi atau kabel |
| `show ip route`, `show ipv6 route` | Isi routing table yang disimpan di **RAM** |
| `show interfaces` | Statistik semua interface. Hanya menampilkan alamat **IPv4** |
| `show ip interface` | Statistik **IPv4** semua interface router |
| `show ipv6 interface` | Statistik **IPv6** semua interface router |

Output kedua perintah `brief` sama dengan 10.2.3.

**show ip route** (daftar Codes dipersingkat):

```
R1# show ip route
Codes: L - local, C - connected, S - static, R - RIP, B - BGP, D - EIGRP, O - OSPF, ...
Gateway of last resort is not set
      192.168.10.0/24 is variably subnetted, 2 subnets, 2 masks
C        192.168.10.0/24 is directly connected, GigabitEthernet0/0/0
L        192.168.10.1/32 is directly connected, GigabitEthernet0/0/0
      209.165.200.0/24 is variably subnetted, 2 subnets, 2 masks
C        209.165.200.224/30 is directly connected, GigabitEthernet0/0/1
L        209.165.200.225/32 is directly connected, GigabitEthernet0/0/1
R1#
```

**show ipv6 route** (daftar Codes dipersingkat):

```
R1# show ipv6 route
IPv6 Routing Table - default - 5 entries
Codes: C - Connected, L - Local, S - Static, ND - ND Default, O - OSPF Intra, ...
C   2001:DB8:ACAD:10::/64 [0/0]
     via GigabitEthernet0/0/0, directly connected
L   2001:DB8:ACAD:10::1/128 [0/0]
     via GigabitEthernet0/0/0, receive
C   2001:DB8:FEED:224::/64 [0/0]
     via GigabitEthernet0/0/1, directly connected
L   2001:DB8:FEED:224::1/128 [0/0]
     via GigabitEthernet0/0/1, receive
L   FF00::/8 [0/0]
     via Null0, receive
R1#
```

**Tambahan:** setiap interface aktif menghasilkan dua entri. **C** adalah jaringannya, **L** adalah alamat interface router itu sendiri (/32 di IPv4, /128 di IPv6).

**show interfaces** (bagian penting):

```
R1# show interfaces gig0/0/0
GigabitEthernet0/0/0 is up, line protocol is up
  Hardware is ISR4321-2x1GE, address is a0e0.af0d.e140 (bia a0e0.af0d.e140)
  Description: Link to LAN
  Internet address is 192.168.10.1/24
  MTU 1500 bytes, BW 100000 Kbit/sec, DLY 100 usec,
     reliability 255/255, txload 1/255, rxload 1/255
  Encapsulation ARPA, loopback not set
  Full Duplex, 100Mbps, link type is auto, media type is RJ45
  ARP type: ARPA, ARP Timeout 04:00:00
  Input queue: 0/375/0/0 (size/max/drops/flushes); Total output drops: 0
  5 minute input rate 0 bits/sec, 0 packets/sec
  5 minute output rate 0 bits/sec, 0 packets/sec
     1180 packets input, 109486 bytes, 0 no buffer
     0 runts, 0 giants, 0 throttles
     0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
     65 packets output, 22292 bytes, 0 underruns
     0 output errors, 0 collisions, 2 interface resets
```

Yang bisa dibaca: MAC address, description, IPv4 address, MTU, bandwidth, duplex, dan jumlah error.

**show ip interface** (bagian penting):

```
R1# show ip interface g0/0/0
GigabitEthernet0/0/0 is up, line protocol is up
  Internet address is 192.168.10.1/24
  Broadcast address is 255.255.255.255
  Address determined by setup command
  MTU is 1500 bytes
  Helper address is not set
  Outgoing access list is not set
  Inbound access list is not set
  Proxy ARP is enabled
  ICMP redirects are always sent
  ICMP unreachables are always sent
  IP CEF switching is enabled
  Network address translation is disabled
```

**show ipv6 interface:**

```
R1# show ipv6 interface g0/0/0
GigabitEthernet0/0/0 is up, line protocol is up
  IPv6 is enabled, link-local address is FE80::868A:8DFF:FE44:49B0
  No Virtual link-local address(es):
  Description: Link to LAN
  Global unicast address(es):
    2001:DB8:ACAD:10::1, subnet is 2001:DB8:ACAD:10::/64
  Joined group address(es):
    FF02::1
    FF02::1:FF00:1
    FF02::1:FF44:49B0
  MTU is 1500 bytes
  ICMP error messages limited to one every 100 milliseconds
  ICMP redirects are enabled
  ICMP unreachables are sent
  ND DAD is enabled, number of DAD attempts: 1
  ND reachable time is 30000 milliseconds (using 30000)
  ND NS retransmit interval is 1000 milliseconds
R1#
```

Link-local address di output ini berbeda dari `show ipv6 interface brief`. Perbedaan itu memang ada di materi sumber.

### 10.2.5 Syntax Checker: Configure Interfaces

Tugas: konfigurasi G0/0/0 dengan description, IPv4, IPv6, lalu aktifkan. Jawaban lengkap:

```
R1# configure terminal
R1(config)# interface gigabitethernet 0/0/0
R1(config-if)# description Link to LAN
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# ipv6 address 2001:db8:acad:10::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
```

Judul soal menyebut "GigabitEthernet 0/0", tetapi perintah yang diminta memakai `0/0/0`. Setelah `exit`, Syntax Checker menampilkan `R1#`. Di router asli prompt-nya `R1(config)#`.

---

## 10.3 Configure the Default Gateway

### 10.3.1 Default Gateway on a Host

- Jika jaringan lokal hanya punya **satu router**, router itulah gateway-nya. Jika ada beberapa, pilih **salah satu** sebagai default gateway.
- Default gateway **hanya dipakai saat host mengirim packet ke jaringan lain**.
- Alamatnya biasanya alamat **interface router yang terhubung ke jaringan lokal host**.
- IP address host dan alamat interface router itu harus berada di **jaringan yang sama**.

```
PC1 .10 --+                                      +-- PC3 .10
          +-- .1 G0/0/0 [R1] G0/0/1 .1 ----------+
PC2 .11 --+                                      +-- PC4 .11
   192.168.10.0/24                          192.168.11.0/24
```

| Pengiriman | Default gateway | Jalannya packet |
|---|---|---|
| PC1 ke PC2 | **Tidak dipakai** | PC1 memakai IPv4 address PC2 dan mengirim langsung lewat switch |
| PC1 ke PC3 | **Dipakai** | PC1 tetap memakai IPv4 address PC3, tetapi packet diteruskan ke G0/0/0 R1. R1 memeriksa routing table, lalu mengirimnya keluar dari G0/0/1 |

Di IPv6 prosesnya sama. Perangkat memakai IPv6 address router lokal sebagai default gateway.

### 10.3.2 Default Gateway on a Switch

Switch Layer 2 **tidak butuh IP address untuk bekerja**. IP dikonfigurasi agar administrator bisa mengelolanya dari jauh.

| Kebutuhan | Yang dikonfigurasi di switch |
|---|---|
| Dikelola lewat jaringan IP lokal | **SVI** dengan IPv4 address dan subnet mask |
| Dikelola dari **jaringan lain** | SVI ditambah **default gateway** |

Perintahnya **`ip default-gateway ip-address`** di **global configuration mode**. Isinya IPv4 address interface router lokal yang terhubung ke switch.

```
S1# show running-config
Building configuration...
!
< Output Omitted >
service password-encryption
!
hostname S1
!
interface Vlan1
 ip address 192.168.10.50 255.255.255.0
!
< Output Omitted >
!
ip default-gateway 192.168.10.1
< Output Omitted >
```

Contoh: administrator di 192.168.11.0/24 membuka koneksi SSH ke S1 di 192.168.10.0/24.

1. Host administrator mengirim packet ke default gateway-nya, yaitu G0/0/1 R1.
2. R1 meneruskannya ke S1 lewat G0/0/0.
3. Source IPv4 packet berasal dari jaringan lain, sehingga S1 butuh default gateway (G0/0/0 R1) untuk **membalas**. Tanpa itu koneksi SSH gagal.

- Default gateway di switch **tidak berlaku untuk PC yang tersambung ke switch**. PC harus punya pengaturan default gateway sendiri di OS-nya.
- SVI juga bisa diberi **IPv6 address**. Default gateway IPv6 tidak perlu diisi manual karena switch menerimanya dari pesan **ICMPv6 Router Advertisement** milik router.

### 10.3.3 Syntax Checker: Configure the Default Gateway

```
S1# configure terminal
S1(config)# ip default-gateway 192.168.10.1
S1(config)#
```

### 10.3.4 Packet Tracer: Connect a Router to a LAN

- Part 1: Display Router Information.
- Part 2: Configure Router Interfaces.
- Part 3: Verify the Configuration.

| Device | Interface | IP Address | Subnet Mask | Default Gateway |
|---|---|---|---|---|
| R1 | G0/0 | 192.168.10.1 | 255.255.255.0 | N/A |
| R1 | G0/1 | 192.168.11.1 | 255.255.255.0 | N/A |
| R1 | S0/0/0 (DCE) | 209.165.200.225 | 255.255.255.252 | N/A |
| R2 | G0/0 | 10.1.1.1 * | 255.255.255.0 * | N/A |
| R2 | G0/1 | 10.1.2.1 | 255.255.255.0 | N/A |
| R2 | S0/0/0 | 209.165.200.226 | 255.255.255.252 | N/A |
| PC1 | NIC | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 |
| PC2 | NIC | 192.168.11.10 | 255.255.255.0 | 192.168.11.1 |
| PC3 | NIC | 10.1.1.10 * | 255.255.255.0 * | 10.1.1.1 * |
| PC4 | NIC | 10.1.2.10 | 255.255.255.0 | 10.1.2.1 |

Tanda `*` berarti baris itu **tidak terbaca di OCR** dan saya isi dari pola alamat lain. Nama perangkat juga tidak terbaca, jadi cocokkan tabel ini dengan file aslinya sebelum dipakai.

Sebagian router sudah dikonfigurasi. Password console: **cisco**. Password privileged EXEC: **class**. Langkah yang terekam hanya Step 1, yaitu menampilkan informasi interface di R1.

### 10.3.5 Packet Tracer: Troubleshoot Default Gateway Issues

Agar bisa berkomunikasi antarjaringan, perangkat butuh **IP address, subnet mask, dan default gateway**. Di aktivitas ini kamu melengkapi dokumentasi jaringan, menguji konektivitas end-to-end, dan memperbaiki masalahnya.

Metode troubleshooting:

1. Periksa dokumentasi jaringan dan lakukan pengujian untuk **mengisolasi masalah**.
2. Tentukan **solusi** yang tepat.
3. **Terapkan** solusinya.
4. **Uji** apakah masalah sudah selesai.
5. **Dokumentasikan** solusinya.

---

## 10.4 Module Practice and Quiz

### 10.4.1 Video: Network Device Differences, Part 1

Video membahas ciri fisik Cisco **4000**, **2900**, dan **1900** Series Router. Isi videonya tidak terekam. Bagian 10.4.2 juga tidak ada di OCR.

### 10.4.3 Packet Tracer: Build a Switch and Router Network (Physical Mode)

- Part 1: Set Up the Topology.
- Part 2: Configure Devices and Verify Connectivity.
- Part 3: Display Device Information.

| Device | Interface | IP Address / Prefix | Default Gateway |
|---|---|---|---|
| R1 | G0/0/0 | 192.168.0.1/24 | N/A |
| R1 | G0/0/1 | 192.168.1.1/24 | N/A |
| PC-A | NIC | 192.168.1.3/24 | 192.168.1.1 |
| PC-B | NIC | 192.168.0.3/24 | 192.168.0.1 |

Default gateway kedua PC tidak terbaca di OCR. Isinya saya turunkan dari interface R1 di jaringan yang sama. Nomor bagian 10.4.3 juga saya simpulkan dari urutannya.

### 10.4.4 What did I learn in this module?

**Configure Initial Router Settings**

- Tujuh tugas: nama perangkat, privileged EXEC, user EXEC, akses Telnet/SSH, enkripsi password, legal notification, simpan konfigurasi.

**Configure Interfaces**

- Interface harus dikonfigurasi agar router bisa dijangkau. Caranya mirip management SVI di switch.
- `no shutdown` mengaktifkan interface, dan interface harus tersambung ke perangkat lain.
- Verifikasi: `show ip interface brief`, `show ipv6 interface brief`, `show ip route`, `show ipv6 route`, `show interfaces`, `show ip interface`, `show ipv6 interface`.

**Configure the Default Gateway**

- Default gateway host adalah alamat interface router di jaringan lokalnya, dan keduanya harus di jaringan yang sama.
- Switch butuh **SVI** untuk dikelola lewat IP dan **`ip default-gateway`** untuk dikelola dari jaringan lain.

### Kunci Jawaban Module Quiz

| No | Pertanyaan | Jawaban | Alasan |
|---|---|---|---|
| 1 | A router boots and enters setup mode. What is the reason for this? | **The configuration file is missing from NVRAM.** | Tanpa startup-config, router menawarkan setup mode. Jika IOS hilang atau rusak, router masuk ROMMON |
| 2 | Which command is used to encrypt all passwords in a router configuration file? | **Router_A(config)# service password-encryption** | `enable secret` hanya melindungi password privileged EXEC |
| 3 | Company policy requires the most secure method to safeguard access to the privileged EXEC and configuration mode. The privileged EXEC password is trustknow1. Which command provides the highest level of security? | **enable secret trustknow1** | Disimpan sebagai hash. `enable password` disimpan plaintext |
| 4 | What will be the response from the router after the command "router(config)# hostname portsmouth" is entered? | **portsmouth(config)#** | Nama berubah seketika, dan mode tetap global configuration |
| 5 | An administrator is configuring a new router to permit out-of-band management access. Which set of commands will allow the required login using a password of cisco? | **line console 0**, **password cisco**, **login** | Out-of-band berarti lewat console. Tanpa `login`, password tidak diminta. VTY adalah in-band |
| 6 | Which command can be used on a Cisco router to display all interfaces, the IPv4 address assigned, and the current status? | **show ip interface brief** | `show interface fa0/1` hanya menampilkan satu interface |
| 7 | Which CLI mode allows users to access all device commands, such as those used for configuration, management, and troubleshooting? | **Privileged EXEC mode** | User EXEC hanya memberi perintah monitoring dasar |
| 8 | What is the purpose of the startup configuration file on a Cisco router? | **To contain the commands that are used to initially configure a router on startup** | Konfigurasi yang sedang dipakai ada di running-config |
| 9 | Which characteristic describes the default gateway of a host computer? | **The logical address of the router interface on the same network as the host computer** | Logical address = IP address |
| 10 | What is the purpose of the banner motd command? | **It provides a way to make announcements to those who log in to a router.** | |
| 11 | A technician is configuring a router to allow for all forms of management access and is trying to type the command login. Which configuration mode should be entered? | **Any line configuration mode** | `login` dipakai di line console dan line VTY |
| 12 | What is stored in the NVRAM of a Cisco router? | **The startup configuration** | Running-config di RAM, IOS di flash, bootup instructions di ROM |
| 13 | Which statement regarding the service password-encryption command is true? | **As soon as the service password-encryption command is entered, all currently set passwords formerly displayed in plain text are encrypted.** | Dijalankan di global configuration mode. `no service password-encryption` tidak mengembalikan password ke plaintext |

Nilai yang terekam: **77%**, setara 10 dari 13 benar. **Lulus**.

OCR hanya merekam pilihanmu di soal 1 dan 7, dan keduanya benar. Tiga soal yang salah tidak bisa dipastikan dari catatan ini. Buka **Review Assessment** di NetAcad untuk melihatnya.

---

## Poin Kunci untuk Ujian

1. Router tidak bisa membuat routing table atau meneruskan packet **sebelum dikonfigurasi**.
2. Urutan konfigurasi awal: **hostname, enable secret, line console 0, line vty 0 4, service password-encryption, banner motd, copy running-config startup-config**.
3. **`enable secret`** lebih aman daripada `enable password`.
4. **`login`** diketik di **line configuration mode**. Tanpa `login`, password line tidak diminta.
5. **Console = out-of-band**. **VTY (Telnet/SSH) = in-band**.
6. **`service password-encryption`** langsung mengenkripsi semua password plaintext yang sudah ada. Versi `no`-nya tidak mendekripsi.
7. **Running-config di RAM**, **startup-config di NVRAM**, **IOS di flash**, **bootup instructions di ROM**.
8. Router masuk **setup mode** jika startup-config tidak ada di NVRAM.
9. Konfigurasi interface: `interface`, `description` (maks. 240 karakter), `ip address`, `ipv6 address`, **`no shutdown`**.
10. Interface baru aktif jika sudah `no shutdown` **dan** tersambung ke perangkat lain. Pada link antar-router, konfigurasi kedua ujungnya.
11. **`show ip interface brief`** menampilkan semua interface, IPv4 address, dan status. Kondisi normal: **up/up**.
12. `show interfaces` hanya menampilkan alamat **IPv4**. Untuk IPv6 pakai `show ipv6 interface`.
13. Di routing table, **C** = jaringan yang terhubung langsung, **L** = alamat interface router sendiri (/32 atau /128).
14. **Default gateway** = IP address interface router di jaringan yang sama dengan host, dan hanya dipakai untuk tujuan di **jaringan lain**.
15. Switch Layer 2 bekerja tanpa IP. Untuk manajemen remote dari jaringan lain, switch butuh **SVI** dan **`ip default-gateway`** (global configuration mode).
16. Default gateway **IPv6** di switch didapat otomatis dari **ICMPv6 Router Advertisement**.
17. Urutan troubleshooting: isolasi masalah, tentukan solusi, terapkan, uji, dokumentasikan.
