# Ujian CITN Modul 1 sampai 3: Soal, Kunci Jawaban, dan Pembahasan

Sumber: OCR layar tanggal 29 November 2026 dari dua percobaan, yaitu `md-sampah/modulExam1-3.md` (percobaan 1) dan `modul.md` (percobaan 2). Isinya 44 soal unik: soal 1 sampai 33 dari percobaan 1, soal 34 sampai 44 baru muncul di percobaan 2.

OCR tidak memuat kunci resmi NetAcad, jadi kunci di bawah disusun dari materi modul 1 sampai 3. Nomor soal dan urutan pilihan diacak tiap percobaan, jadi cocokkan **teks** soal dan jawabannya.

## Hasil Percobaan Terekam

| Learning objective                                  | Percobaan 1           | Percobaan 2     |
| --------------------------------------------------- | --------------------- | --------------- |
| Basic Device Management: Initial Device Config, CLI | 45,8%                 | 84,6%           |
| Network Basics: Network Fundamentals, Trends        | 50%                   | 100%            |
| Network Basics: Protocols, Network Access           | 44,4%                 | 77,3%           |
| **Nilai total**                                     | **45%** (belum lulus) | **85%** (lulus) |

Rekaman tidak menunjukkan soal mana yang dijawab salah. Bagian terlemah di percobaan 2 adalah Protocols dan Network Access.

---

## Soal dan Pembahasan

### Soal 1

What type of network traffic requires QoS?

- A. email
- B. wiki
- C. on-line purchasing
- D. video conferencing

**Jawaban: D. video conferencing**

Video conference berlangsung _real-time_, sehingga delay atau paket hilang langsung terasa sebagai suara putus dan gambar patah. Email, wiki, dan belanja daring masih bisa dipakai walau datanya terlambat beberapa detik. (Materi 1.6.4)

### Soal 2

Match each characteristic to its corresponding Internet connectivity type.

Pilihan: cable, DSL, dialup telephone, satellite.

| Karakteristik                                           | Jawaban              | Alasan                                                                    |
| ------------------------------------------------------- | -------------------- | ------------------------------------------------------------------------- |
| typically has very low bandwidth                        | **dialup telephone** | Modem lewat saluran telepon, tidak cocok untuk transfer data besar        |
| high bandwidth connection that runs over telephone line | **DSL**              | Memakai saluran telepon, bandwidth tinggi, _always-on_                    |
| not suited for heavily wooded areas                     | **satellite**        | Parabola butuh pandangan bebas ke satelit, pepohonan lebat menghalanginya |
| uses coaxial cable as a medium                          | **cable**            | Internet kabel menumpang kabel coaxial TV berlangganan                    |

(Materi 1.5.2)

### Soal 3

Match the definitions to their respective CLI hot keys and shortcuts.

Pilihan: `?`, Tab, Ctrl-Shift-6, Space bar, Up Arrow.

| Definisi                                              | Jawaban          |
| ----------------------------------------------------- | ---------------- |
| aborts commands such as trace and ping                | **Ctrl-Shift-6** |
| provides context-sensitive help                       | **?**            |
| displays the next screen                              | **Space bar**    |
| completes abbreviated commands and parameters         | **Tab**          |
| scrolls backwards through previously entered commands | **Up Arrow**     |

Space bar berlaku saat muncul `--More--`. Tombol Enter di situ hanya maju satu baris. (Materi 2.3.3 dan 2.3.5)

### Soal 4

```text
SW1(config)# enable password letmein
SW1(config)# enable secret secretin
SW1(config)# line console 0
SW1(config-line)# password lineconin
SW1(config-line)# login
SW1(config-line)# exit
SW1(config)# line vty 0 15
SW1(config-line)# password linevtyin
SW1(config-line)# login
SW1(config-line)# end
```

Refer to the exhibit. A network administrator is configuring access control to switch SW1. If the administrator uses a console connection to connect to the switch, which password is needed to access user EXEC mode?

- A. linevtyin
- B. letmein
- C. lineconin
- D. secretin

**Jawaban: C. lineconin**

Koneksi console diatur di `line console 0`, dan password di situ adalah `lineconin`. `linevtyin` dipakai untuk akses jarak jauh (Telnet atau SSH). `secretin` dipakai untuk masuk privileged EXEC. `letmein` diabaikan karena `enable secret` mengalahkan `enable password`. (Materi 2.4.3)

### Soal 5

A technician configures a switch with these commands:

```text
SwitchA(config)# interface vlan 1
SwitchA(config-if)# ip address 192.168.1.1 255.255.255.0
SwitchA(config-if)# no shutdown
```

What is the technician configuring?

- A. Telnet access
- B. Physical switchport access
- C. SVI
- D. Password encryption

**Jawaban: C. SVI**

`interface vlan 1` masuk ke Switch Virtual Interface bawaan, lalu diberi IP dan diaktifkan. Telnet access masih memerlukan konfigurasi `line vty`. Port fisik diatur lewat `interface fastethernet` atau sejenisnya. (Materi 2.7.4)

### Soal 6

While trying to solve a network issue, a technician made multiple changes to the current router configuration file. The changes did not solve the problem and were not saved. What action can the technician take to discard the changes and work with the file in NVRAM?

- A. Close and reopen the terminal emulation software.
- B. Issue the `copy startup-config running-config` command.
- C. Delete the `vlan.dat` file and reboot the device.
- D. Issue the `reload` command without saving the running configuration.

**Jawaban: D. reload tanpa menyimpan**

Perubahan yang belum disimpan hanya ada di RAM. Saat `reload`, isi RAM hilang dan perangkat memuat startup-config dari NVRAM. Jawab `no` ketika ditanya apakah konfigurasi mau disimpan. Pilihan B menggabungkan startup-config ke running-config, sehingga perintah tambahan yang tadi diketik bisa tetap tertinggal. (Materi 2.5.2)

### Soal 7

What are three characteristics of an SVI? (Choose three.)

- A. It is designed as a security protocol to protect switch ports.
- B. It is a special interface that allows connectivity by different types of media.
- C. It is required to allow connectivity by any device at any location.
- D. It provides a means to remotely manage a switch.
- E. It is not associated with any physical interface on a switch.
- F. It is associated with VLAN1 by default.

**Jawaban: D, E, F**

SVI adalah interface virtual tanpa port fisik (E), SVI bawaannya VLAN 1 (F), dan gunanya untuk mengelola switch dari jarak jauh (D). Perangkat tetap bisa saling terhubung lewat switch walau SVI tidak dikonfigurasi, jadi C salah. (Materi 2.6.2 dan 2.7.4)

### Soal 8

What command is used to verify the condition of the switch interfaces, including the status of the interfaces and a configured IP address?

- A. `ipconfig`
- B. `ping`
- C. `show ip interface brief`
- D. `traceroute`

**Jawaban: C. show ip interface brief**

Perintah ini menampilkan ringkasan tiap interface: IP address, status, dan protocol. `ipconfig` adalah perintah Windows, `ping` menguji konektivitas, dan `traceroute` melacak jalur ke tujuan. (Materi 2.8)

### Soal 9

Which interface allows remote management of a Layer 2 switch?

- A. the first Ethernet port interface
- B. the switch virtual interface
- C. the console port interface
- D. the AUX interface

**Jawaban: B. the switch virtual interface**

Port fisik switch Layer 2 tidak menerima IP address, sehingga manajemen jarak jauh lewat SVI. Console port dipakai untuk akses langsung dengan kabel (_out-of-band_). (Materi 2.7.4)

### Soal 10

What command will prevent all unencrypted passwords from displaying in plain text in a configuration file?

- A. `(config-line)# password secret`
- B. `(config)# enable secret Secret_Password`
- C. `(config)# enable secret Encrypted_Password`
- D. `(config)# service password-encryption`
- E. `(config)# enable password secret`

**Jawaban: D. service password-encryption**

Perintah ini mengenkripsi semua password _plaintext_ di berkas konfigurasi. `enable secret` hanya melindungi password privileged EXEC, dan `Secret_Password` atau `Encrypted_Password` cuma nilai password yang diketik. (Materi 2.4.4)

### Soal 11

In the `show running-config` command, which part of the syntax is represented by `running-config`?

- A. a variable
- B. the command
- C. a prompt
- D. a keyword

**Jawaban: D. a keyword**

`show` adalah perintah, sedangkan `running-config` adalah keyword, yaitu parameter yang sudah ditentukan IOS. Nilai yang diisi pengguna, seperti alamat IP pada `ping`, disebut argument. (Materi 2.3.1)

### Soal 12

How is SSH different from Telnet?

- A. SSH requires the use of the PuTTY terminal emulation program. Tera Term must be used to connect to devices through the use of Telnet.
- B. SSH makes connections over the network, whereas Telnet is for out-of-band access.
- C. SSH must be configured over an active network connection, whereas Telnet is used to connect to a device from a console connection.
- D. SSH provides security to remote sessions by encrypting messages and using user authentication. Telnet is considered insecure and sends messages in plaintext.

**Jawaban: D**

Keduanya akses jarak jauh lewat jaringan. Bedanya di keamanan: SSH mengenkripsi sesi, Telnet mengirim semuanya sebagai teks biasa, termasuk password. (Materi 2.1.4)

### Soal 13

Which two host names follow the guidelines for naming conventions on Cisco IOS devices? (Choose two.)

- A. `Rm-3-switch-2A4`
- B. `Floor(15)`
- C. `Branch2!`
- D. `swBranch799`
- E. `HO Floor 17`

**Jawaban: A dan D**

Hostname harus diawali huruf, diakhiri huruf atau angka, hanya berisi huruf, angka, dan tanda hubung, tanpa spasi, dan kurang dari 64 karakter. B memakai tanda kurung, C memakai `!`, E memakai spasi. (Materi 2.4.1)

### Soal 14

After making configuration changes on a Cisco switch, a network administrator issues a `copy running-config startup-config` command. What is the result of issuing this command?

- A. The current IOS file will be replaced with the newly configured file.
- B. The configuration changes will be removed and the original configuration will be restored.
- C. The new configuration will be stored in flash memory.
- D. The new configuration will be loaded if the switch is restarted.

**Jawaban: D**

Running-config (RAM) disalin ke startup-config di **NVRAM**, dan berkas itulah yang dimuat saat switch menyala ulang. C salah karena flash menyimpan IOS, bukan startup-config. (Materi 2.5.1)

### Soal 15

A network administrator enters the `service password-encryption` command into the configuration mode of a router. What does this command accomplish?

- A. This command enables a strong encryption algorithm for the enable secret password command.
- B. This command encrypts passwords as they are transmitted across serial WAN links.
- C. This command automatically encrypts passwords in configuration files that are currently stored in NVRAM.
- D. This command prevents someone from viewing the running configuration passwords.
- E. This command provides an exclusive encrypted password for external service personnel who are required to do router maintenance.

**Jawaban: D**

Password di running-config langsung tampil dalam bentuk terenkripsi (tipe 7). C menjebak: startup-config di NVRAM baru ikut berubah setelah running-config disimpan. B salah karena enkripsi ini hanya berlaku di berkas konfigurasi. Enkripsi tipe 7 tergolong lemah, jadi D berarti password tidak terbaca sekilas, bukan kebal dibongkar. (Materi 2.4.4)

### Soal 16

An administrator uses the Ctrl-Shift-6 key combination on a switch after issuing the `ping` command. What is the purpose of using these keystrokes?

- A. to exit to a different configuration mode
- B. to restart the ping process
- C. to allow the user to complete the command
- D. to interrupt the ping process

**Jawaban: D. to interrupt the ping process**

Ctrl-Shift-6 menghentikan ping, traceroute, dan DNS lookup. Untuk keluar dari mode konfigurasi dipakai Ctrl-Z. (Materi 2.3.5)

### Soal 17

Which name is assigned to the transport layer PDU?

- A. bits
- B. packet
- C. segment
- D. frame
- E. data

**Jawaban: C. segment**

Urutan PDU: data (application), segment (transport), packet (network), frame (data link), bits (physical). Pada UDP, PDU transport disebut datagram. (Materi 3.6.3)

### Soal 18

At which layer of the OSI model would a logical address be added during encapsulation?

- A. data link layer
- B. network layer
- C. physical layer
- D. transport layer

**Jawaban: B. network layer**

Alamat logis adalah IP address, ditambahkan di network layer. Data link menambahkan alamat fisik (MAC), transport menambahkan nomor port. (Materi 3.7.1)

### Soal 19

Which PDU format is used when bits are received from the network medium by the NIC of a host?

- A. frame
- B. packet
- C. segment
- D. file

**Jawaban: A. frame**

De-encapsulation berjalan dari bawah ke atas: bits, frame, packet, segment, data. NIC menyusun bits yang diterima menjadi frame. (Materi 3.6.4 dan 3.6.5)

### Soal 20

What is an advantage of network devices using open standard protocols?

- A. Competition and innovation are limited to specific types of products.
- B. Network communications is confined to data transfers between devices from the same vendor.
- C. Internet access can be controlled by a single ISP in each market.
- D. A client host and a server running different operating systems can successfully exchange data.

**Jawaban: D**

Standar terbuka membuat produk dan sistem operasi yang berbeda bisa saling bertukar data. Tiga pilihan lain menggambarkan pembatasan, kebalikan dari tujuan standar terbuka. (Materi 3.4.1)

### Soal 21

What process involves placing one PDU inside of another PDU?

- A. segmentation
- B. encapsulation
- C. flow control
- D. encoding

**Jawaban: B. encapsulation**

Contohnya TCP segment dimasukkan ke dalam IP packet. Segmentation memecah data menjadi potongan kecil, dan encoding mengubah informasi ke bentuk yang cocok untuk dikirim. (Materi 3.6.3 sampai 3.6.5)

### Soal 22

What method can be used by two computers to ensure that packets are not dropped because too much data is being sent too quickly?

- A. encapsulation
- B. flow control
- C. response timeout
- D. access method

**Jawaban: B. flow control**

Flow control mengatur laju pengiriman agar penerima tidak kewalahan. (Materi 3.1.9)

### Soal 23

Which statement accurately describes a TCP/IP encapsulation process when a PC is sending data to the network?

- A. Packets are sent from the network access layer to the transport layer.
- B. Segments are sent from the transport layer to the internet layer.
- C. Frames are sent from the network access layer to the internet layer.
- D. Data is sent from the internet layer to the network access layer.

**Jawaban: B**

Saat mengirim, arah encapsulation selalu turun: application, transport, internet, network access. A dan C bergerak naik. D salah karena yang keluar dari internet layer adalah packet. (Materi 3.6.4)

### Soal 24

What three application layer protocols are part of the TCP/IP protocol suite? (Choose three.)

- A. NAT
- B. PPP
- C. ARP
- D. FTP
- E. DHCP
- F. DNS

**Jawaban: D, E, F (FTP, DHCP, DNS)**

NAT berada di internet layer. ARP ditempatkan kursus ini di network access layer, dan PPP juga protokol lapisan bawah. (Materi 3.3.4)

### Soal 25

Exhibit (disusun ulang dari label yang terbaca OCR, susunan kabelnya perkiraan):

```text
HostA --- SwitchA --- RouterA --- RouterB --- SwitchB --- ServerB
```

Refer to the exhibit. ServerB is attempting to contact HostA. Which two statements correctly identify the addressing that ServerB will generate in the process? (Choose two.)

- A. ServerB will generate a packet with the destination IP address of HostA.
- B. ServerB will generate a frame with the destination MAC address of RouterB.
- C. ServerB will generate a frame with the destination MAC address of SwitchB.
- D. ServerB will generate a packet with the destination IP address of RouterB.
- E. ServerB will generate a packet with the destination IP address of RouterA.
- F. ServerB will generate a frame with the destination MAC address of RouterA.

**Jawaban: A dan B**

IP tujuan tetap milik tujuan akhir, yaitu HostA. MAC tujuan adalah perangkat berikutnya di jaringan yang sama, yaitu default gateway ServerB (RouterB). Switch hanya meneruskan frame dan tidak menjadi alamat tujuannya. (Materi 3.7.5 sampai 3.7.8)

### Soal 26

Which method allows a computer to react accordingly when it requests data from a server and the server takes too long to respond?

- A. encapsulation
- B. response timeout
- C. access method
- D. flow control

**Jawaban: B. response timeout**

Response timeout menentukan berapa lama perangkat menunggu balasan dan apa tindakannya jika batas itu terlewat. Bandingkan dengan soal 22: flow control mengurus **laju** kirim, response timeout mengurus **lama menunggu**. (Materi 3.1.9)

### Soal 27

When IPv4 addressing is manually configured on a web server, which property of the IPv4 configuration identifies the network and host portion for an IPv4 address?

- A. DNS server address
- B. Default gateway
- C. Subnet mask
- D. DHCP server address

**Jawaban: C. Subnet mask**

Subnet mask menentukan batas antara network portion dan host portion. (Materi 3.7.2)

### Soal 28

Why would a Layer 2 switch need an IP address?

- A. to enable the switch to send broadcast frames to attached PCs
- B. to enable the switch to function as a default gateway
- C. to enable the switch to receive frames from attached PCs
- D. to enable the switch to be managed remotely

**Jawaban: D. to enable the switch to be managed remotely**

Switch Layer 2 meneruskan frame berdasarkan MAC address tanpa perlu IP. IP pada SVI hanya untuk manajemen jarak jauh. (Materi 2.6.2 dan 2.7.4)

### Soal 29

```text
Switch1> config t
% Invalid input detected at '^' marker.
```

Refer to the exhibit. An administrator is trying to configure the switch but receives the error message that is displayed in the exhibit. What is the problem?

- A. The administrator must connect via the console port to access global configuration mode.
- B. The entire command, `configure terminal`, must be used.
- C. The administrator is already in global configuration mode.
- D. The administrator must first enter privileged EXEC mode before issuing the command.

**Jawaban: D**

Prompt `>` menandakan user EXEC. Ketik `enable` sampai prompt menjadi `#`, baru jalankan `config t`. Singkatan `config t` sendiri sah, jadi B salah. (Materi 2.2.4)

### Soal 30

Open the PT Activity. Perform the tasks in the activity instructions and then answer the question. What is the IP address of the switch virtual interface (SVI) on Switch0?

- A. 192.168.5.0
- B. 192.168.5.10
- C. 192.168.10.1
- D. 192.168.10.5

**Jawaban: B. 192.168.5.10**

Terbukti dari keluaran `show ip interface` yang terekam pada switch (hostname terbaca `LocalSw0`):

```text
Vlan1 is up, line protocol is up
  Internet address is 192.168.5.10/24
```

`show ip interface brief` juga menampilkan alamat ini. File aktivitasnya kemungkinan `PT7.2.1` di folder `cisco/`. Bukti ini berasal dari percobaan 1. Percobaan 2 hanya merekam tiga pilihan (A, C, D) tanpa keluaran Packet Tracer, jadi periksa lagi alamatnya jika aktivitas diulang. (Materi 2.7.4)

### Soal 31

Which device performs the function of determining the path that messages should take through internetworks?

- A. a firewall
- B. a router
- C. a DSL modem
- D. a web server

**Jawaban: B. a router**

Router memilih jalur antarjaringan. Firewall menyaring lalu lintas, modem DSL menghubungkan ke ISP, web server menyajikan halaman web. (Materi 1.2.4)

### Soal 32

What term describes a policy that allows network devices to manage the flow of data to give priority to voice and video?

- A. intranet
- B. internet
- C. extranet
- D. quality of service

**Jawaban: D. quality of service**

QoS adalah kebijakan prioritas lalu lintas, terutama suara dan video yang peka waktu. (Materi 1.6.4)

### Soal 33

At which OSI layer is a source IP address added to a PDU during the encapsulation process?

- A. application layer
- B. presentation layer
- C. data link layer
- D. network layer

**Jawaban: D. network layer**

IP address, baik sumber maupun tujuan, masuk di header network layer. (Materi 3.7.1)

---

## Soal Tambahan dari Percobaan 2

### Soal 34

Match the description to the organization.

Pilihan: ISO, IANA, ISOC.

| Deskripsi                                                                                                                                                                                               | Jawaban  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| This organization promotes the open development, evolution, and use of the Internet throughout the world.                                                                                               | **ISOC** |
| This organization is the largest developer of international standards in the world for a wide variety of products and services. It is known for its Open Systems Interconnection (OSI) reference model. | **ISO**  |
| This organization is responsible for overseeing and managing IP address allocation, domain name management, and protocol identifiers.                                                                   | **IANA** |

Kata kuncinya: ISOC mempromosikan internet terbuka, ISO membuat model OSI, IANA mengelola alokasi alamat dan nama domain. (Materi 3.4.2)

### Soal 35

A user is implementing security on a small office network. Which two actions would provide the minimum security requirements for this network? (Choose two.)

- A. installing a wireless network
- B. implementing a firewall
- C. adding a dedicated intrusion prevention device
- D. installing antivirus software
- E. implementing an intrusion detection system

**Jawaban: B dan D**

Keamanan dasar rumah dan kantor kecil adalah antivirus (beserta antispyware) di end device dan firewall untuk memblokir akses tak sah. Perangkat IPS khusus termasuk solusi jaringan besar. (Materi 1.8.2)

### Soal 36

What function does pressing the Tab key have when entering a command in IOS?

- A. It exits configuration mode and returns to user EXEC mode.
- B. It aborts the current command and returns to configuration mode.
- C. It completes the remainder of a partially typed word in a command.
- D. It moves the cursor to the beginning of the next line.

**Jawaban: C**

Tab melengkapi kata yang baru diketik sebagian, asalkan awalannya sudah unik. (Materi 2.3.5)

### Soal 37

Which command or key combination allows a user to return to the previous level in the command hierarchy?

- A. `Ctrl-C`
- B. `exit`
- C. `end`
- D. `Ctrl-Z`

**Jawaban: B. exit**

`exit` naik **satu** tingkat. `end`, Ctrl-Z, dan Ctrl-C dari mode konfigurasi langsung kembali ke privileged EXEC. (Materi 2.2.4 dan 2.3.5)

### Soal 38

Passwords can be used to restrict access to all or parts of the Cisco IOS. Select the modes and interfaces that can be protected with passwords. (Choose three.)

- A. Router configuration mode
- B. BootIOS mode
- C. console interface
- D. Ethernet interface
- E. VTY interface
- F. Privileged EXEC mode

**Jawaban: C, E, F**

Tiga titik yang diamankan: console (`line console 0`), VTY (`line vty 0 15`), dan privileged EXEC (`enable secret`). (Materi 2.4.3)

### Soal 39

A web client is receiving a response for a web page from a web server. From the perspective of the client, what is the correct order of the protocol stack that is used to decode the received transmission?

- A. Ethernet, TCP, IP, HTTP
- B. HTTP, Ethernet, IP, TCP
- C. HTTP, TCP, IP, Ethernet
- D. Ethernet, IP, TCP, HTTP

**Jawaban: D. Ethernet, IP, TCP, HTTP**

Penerima melakukan de-encapsulation dari bawah ke atas. C adalah urutan di sisi **pengirim**. (Materi 3.3.5)

### Soal 40

Which two OSI model layers have the same functionality as a single layer of the TCP/IP model? (Choose two.)

- A. network
- B. session
- C. physical
- D. data link
- E. transport

**Jawaban: C dan D (physical dan data link)**

Keduanya digabung menjadi network access layer di TCP/IP. Session memang termasuk application layer TCP/IP bersama presentation dan application, tetapi dua pasangannya tidak ada di pilihan. Network dan transport masing-masing punya padanan sendiri. (Materi 3.5.4)

### Soal 41

What is a characteristic of multicast messages?

- A. They are sent to all hosts on a network.
- B. They are sent to a single destination.
- C. They are sent to a select group of hosts.
- D. They must be acknowledged.

**Jawaban: C**

Multicast dikirim ke satu kelompok host. A adalah broadcast, B adalah unicast. (Materi 3.1.10)

### Soal 42

Which statement is correct about network protocols?

- A. Network protocols define the type of hardware that is used and how it is mounted in racks.
- B. They define how messages are exchanged between the source and the destination.
- C. They all function in the network access layer of TCP/IP.
- D. They are only required for exchange of messages between devices on remote networks.

**Jawaban: B**

Protokol menetapkan format dan aturan pertukaran pesan. Protokol bekerja di berbagai lapisan dan dibutuhkan juga di jaringan lokal. (Materi 3.2.1)

### Soal 43

What term describes a computing model where server software runs on dedicated computers?

- A. extranet
- B. internet
- C. intranet
- D. client/server

**Jawaban: D. client/server**

Pada model client/server, komputer server menjalankan perangkat lunak yang melayani permintaan client. Jika satu komputer merangkap keduanya, namanya peer-to-peer. (Materi 1.2.1 dan 1.2.2)

### Soal 44

At which OSI layer is a destination MAC address added to a PDU during the encapsulation process?

- A. data link layer
- B. application layer
- C. transport layer
- D. network layer

**Jawaban: A. data link layer**

MAC address adalah alamat fisik di header frame. Bandingkan dengan soal 33: IP address ditambahkan di network layer. (Materi 3.7.1)

---

## Ringkasan Kunci

| No  | Jawaban                         | No  | Jawaban                                 |
| --- | ------------------------------- | --- | --------------------------------------- |
| 1   | D (video conferencing)          | 23  | B (segment ke internet layer)           |
| 2   | Lihat tabel soal 2              | 24  | D, E, F (FTP, DHCP, DNS)                |
| 3   | Lihat tabel soal 3              | 25  | A, B                                    |
| 4   | C (lineconin)                   | 26  | B (response timeout)                    |
| 5   | C (SVI)                         | 27  | C (subnet mask)                         |
| 6   | D (reload tanpa simpan)         | 28  | D (manajemen jarak jauh)                |
| 7   | D, E, F                         | 29  | D (masuk privileged EXEC dulu)          |
| 8   | C (show ip interface brief)     | 30  | B (192.168.5.10)                        |
| 9   | B (SVI)                         | 31  | B (router)                              |
| 10  | D (service password-encryption) | 32  | D (QoS)                                 |
| 11  | D (keyword)                     | 33  | D (network layer)                       |
| 12  | D (SSH terenkripsi)             | 34  | Lihat tabel soal 34                     |
| 13  | A, D                            | 35  | B, D (firewall, antivirus)              |
| 14  | D (dimuat saat restart)         | 36  | C (melengkapi kata)                     |
| 15  | D (password tidak terbaca)      | 37  | B (exit)                                |
| 16  | D (hentikan ping)               | 38  | C, E, F (console, VTY, privileged EXEC) |
| 17  | C (segment)                     | 39  | D (Ethernet, IP, TCP, HTTP)             |
| 18  | B (network layer)               | 40  | C, D (physical, data link)              |
| 19  | A (frame)                       | 41  | C (kelompok host)                       |
| 20  | D (beda OS bisa bertukar data)  | 42  | B (aturan pertukaran pesan)             |
| 21  | B (encapsulation)               | 43  | D (client/server)                       |
| 22  | B (flow control)                | 44  | A (data link layer)                     |

## Nomor di Percobaan 2

Urutan soal percobaan 2 dan nomornya di berkas ini. Soal nomor 8 pada percobaan 2 tidak terekam.

| Percobaan 2 | Berkas ini    | Percobaan 2 | Berkas ini |
| ----------- | ------------- | ----------- | ---------- |
| 1           | 34            | 18          | 39         |
| 2           | 35            | 19          | 40         |
| 3           | 3             | 20          | 41         |
| 4           | 16            | 21          | 25         |
| 5           | 36            | 22          | 42         |
| 6           | 7             | 23          | 19         |
| 7           | 8             | 24          | 27         |
| 8           | tidak terekam | 25          | 26         |
| 9           | 9             | 26          | 24         |
| 10          | 14            | 27          | 17         |
| 11          | 10            | 28          | 29         |
| 12          | 13            | 29          | 28         |
| 13          | 37            | 30          | 31         |
| 14          | 38            | 31          | 30         |
| 15          | 15            | 32          | 43         |
| 16          | 11            | 33          | 44         |
| 17          | 23            |             |            |

## Pasangan yang Mudah Tertukar

| Konsep                                   | Pembeda                                                             |
| ---------------------------------------- | ------------------------------------------------------------------- |
| `enable secret` dan `enable password`    | Jika keduanya ada, `enable secret` yang berlaku                     |
| `line console 0` dan `line vty 0 15`     | Console untuk akses langsung lewat kabel, VTY untuk Telnet atau SSH |
| running-config dan startup-config        | RAM dan hilang saat mati, NVRAM dan tetap ada                       |
| flow control dan response timeout        | Laju pengiriman, lama menunggu balasan                              |
| segmentation dan encapsulation           | Memecah data, membungkus PDU ke PDU lain                            |
| IP tujuan dan MAC tujuan (beda jaringan) | IP menunjuk tujuan akhir, MAC menunjuk default gateway              |
| `exit` dan `end` atau Ctrl-Z             | Naik satu tingkat, langsung ke privileged EXEC                      |
| ISOC, ISO, dan IANA                      | Promosi internet terbuka, model OSI, alokasi alamat dan nama domain |
| urutan kirim dan urutan terima           | Kirim: HTTP, TCP, IP, Ethernet. Terima: kebalikannya                |
| unicast, multicast, broadcast            | Satu tujuan, satu kelompok, semua host                              |

## Catatan Pemulihan OCR

- Soal yang terekam berulang digabung menjadi satu. Versi berbahasa Indonesia hasil terjemahan mesin pada soal 10 dibuang.
- Teks yang rusak dikoreksi, misalnya `vian` menjadi `vlan`, `CNIL/Z` menjadi `CNTL/Z`, dan `19216850` menjadi `192.168.5.0`.
- Pilihan C pada soal 5 hanya terbaca `su`. Bacaan **SVI** adalah pemulihan berdasarkan konteks.
- Pilihan E pada soal 13 lebih sering terbaca `HoFloor17`, sekali terbaca `HO Floor 17`. Yang dipakai versi berspasi, karena soal meminta tepat dua jawaban dan A serta D sudah memenuhi aturan. OCR kemungkinan menghilangkan spasinya.
