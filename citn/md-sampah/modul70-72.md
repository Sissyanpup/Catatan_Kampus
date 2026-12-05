
## Bagian 1
<!-- 2026-12-05 22:21:26 -->

7.0.1 Why should I take this module?
Welcome to Ethernet Switching!
If you are planning to become a network administrator or a network architect, you will definitely need to know about Ethernet and
Ethernet switching. The two most prominent LAN technologies in use today are Ethernet and WLAN. Ethernet supports bandwidths of up
to 100 Gbps, which explains its popularity. This module contains a lab using Wireshark in which you can look at Ethernet frames and
another lab where you view network device MAC addresses. There are also some instructional videos to help you better understand
Ethernet. By the time you have finished this module, you too could create a switched network that uses Ethernet!

: | — - ta NAN a

Ta’ t ne - " - me | ~~ eq “3 3

J . 1 « 1 a — A, » “ ~ ~ om 2 ,
hg aA = e io Lp KS * a # Ta ;


## Bagian 2
<!-- 2026-12-05 22:22:28 -->

7.0.2 What will | learn to do in this module?
Module Title: Ethernet Switching
Module Objective: Explain how Ethernet operates in a switched network.
Topic Title Topic Objective
Ethernet Frame Explain how the Ethernet sublayers are related to the frame fields.
Ethernet MAC Address Describe the Ethernet MAC address.
The MAC Address Table Explain how a switch builds its MAC address table and forwards frames.
Switch Speeds and Forwarding Describe switch forwarding methods and port settings available on Layer 2 switch
Methods ports.


## Bagian 3
<!-- 2026-12-05 22:22:40 -->

7.1.1 Ethernet Encapsulation
This module starts with a discussion of Ethernet technology including an explanation of MAC sublayer and the Ethernet frame fields.
Ethernet is one of two LAN technologies used today, with the other being wireless LANs (WLANs). Ethernet uses wired communications,
including twisted pair, fiber-optic links, and coaxial cables.
Ethernet operates in the data link layer and the physical layer. It is a family of networking technologies defined in the IEEE 802.2 and
802.3 standards. Ethernet supports data bandwidths of the following:

- 10 Mbps

- 100 Mbps

+ 1000 Mbps (1 Gbps)

+ 10,000 Mbps (10 Gbps)

- 40,000 Mbps (40 Gbps)

+ 100,000 Mbps (100 Gbps)
As shown in the figure, Ethernet standards define both the Layer 2 protocols and the Layer 1 technologies.
Ethernet and the OSI Model


## Bagian 4
<!-- 2026-12-05 22:22:53 -->

. LLC 802.2
Data Link
302.3 Ethernet
Physical
Ethernet is defined by data link layer and physical layer protocols.


## Bagian 5
<!-- 2026-12-05 22:22:56 -->

7.1.2 Data Link Sublayers

IEEE 802 LAN/MAN protocols, including Ethernet, use the following two separate sublayers of the data link layer to operate. They are the
Logical Link Control (LLC) and the Media Access Control (MAC), as shown in the figure.

Recall that LLC and MAC have the following roles in the data link layer:

- LLC Sublayer - This IEEE 802.2 sublayer communicates between the networking software at the upper layers and the device
hardware at the lower layers. It places information in the frame that identifies which network layer protocol is being used for the
frame. This information allows multiple Layer 3 protocols, such as IPv4 and IPv6, to use the same network interface and media.

. MAC Sublayer - This sublayer (IEEE 802.3, 802.11, or 802.15 for example) is implemented in hardware and is responsible for data
encapsulation and media access control. It provides data link layer addressing and is integrated with various physical layer
technologies.

Network Network Layer Protocol


## Bagian 6
<!-- 2026-12-05 22:23:00 -->

Network Network Layer Protocol
LLC Sublayer LLC Sublayer - IEEE 802.2
Data Link
Ethernet WLAN WPAN
IEEE 802.3 IEEE 802.11 IEEE 802.15
MAC Sublayer
Various Ethernet Various WLAN Various WPAN
standards for Fast standards for standards for
Ethernet, Gigabit different types of Bluetooth, RFID,
Ethernet, etc. wireless etc.
communications
Physical


## Bagian 7
<!-- 2026-12-05 22:23:28 -->

7.1.3 MAC Sublayer
The MAC sublayer is responsible for data encapsulation and accessing the media.
Data Encapsulation
IEEE 802.3 data encapsulation includes the following:

- Ethernet frame - This is the internal structure of the Ethernet frame.

- Ethernet Addressing - The Ethernet frame includes both a source and destination MAC address to deliver the Ethernet frame from

Ethernet NIC to Ethernet NIC on the same LAN.

. Ethernet Error detection - The Ethernet frame includes a frame check sequence (FCS) trailer used for error detection.
Accessing the Media
As shown in the figure, the IEEE 802.3 MAC sublayer includes the specifications for different Ethernet communications standards over
various types of media including copper and fiber.
Ethernet Standards in the MAC Sublayer

Network Network Layered Protocol


## Bagian 8
<!-- 2026-12-05 22:23:43 -->

Ethernet Standards in the MAC Sublayer
Network Network Layered Protocol
LLC Sublayer LLC Sublayer-IEEE 802.2
Data Link
Ethernet-IEEE 802.3
MAC Sublayer
IEEE 802.3u IEEE 802.3z IEEE 802.3ab IEEE 802.3ae Etc.
Fast Ethernet Gigabit Ethernet Gigabit Ethernet 10 Gigabit
over Fiber over Copper Ethernet
over Fiber
Physical
Recall that legacy Ethernet using a bus topology or hubs, is a shared, half-duplex medium. Ethernet over a half-duplex medium uses a
contention-based access method, carrier sense multiple access/collision detection (CSMA/CD) This ensures that only one device is


## Bagian 9
<!-- 2026-12-05 22:23:47 -->

over Fiber over Copper there’
over Fiber
Physical
Recall that legacy Ethernet using a bus topology or hubs, is a shared, half-duplex medium. Ethernet over a half-duplex medium uses a
contention-based access method, carrier sense multiple access/collision detection (CSMA/CD) This ensures that only one device is
transmitting at a time. CSMA/CD allows multiple devices to share the same half-duplex medium, detecting a collision when more than
one device attempts to transmit simultaneously. It also provides a back-off algorithm for retransmission.
Ethernet LANs of today use switches that operate in full-duplex. Full-duplex communications with Ethernet switches do not require
access control through CSMA/CD.
h C wd | aka Pa “
: | | : tr. a
| |
Vj 1 “TN } . “ k Li . — '
‘| | e | Ms iy “ ’ 5 a
| | | \ \ 1 ‘ , » .
| | Ng — ON
| J : te OM is ' SE ol
‘ » . " -
N ~ N : ;
| & = | / :


## Bagian 10
<!-- 2026-12-05 22:23:52 -->

7.1.4 Ethernet Frame Fields
The minimum Ethernet frame size is 64 bytes and the expected maximum is 1518 bytes. This includes all bytes from the destination MAC
address field through the frame check seguence (FCS) field. The preamble field is not included when describing the size of the frame.
Note: The frame size may be larger if additional reguirements are included, such as VLAN tagging. VLAN tagging is beyond the scope of
this course.
Any frame less than 64 bytes in length is considered a “collision fragment” or “runt frame” and is automatically discarded by receiving
stations. Frames with more than 1500 bytes of data are considered “jumbo” or “baby giant frames”.
If the size of a transmitted frame is less than the minimum, or greater than the maximum, the receiving device drops the frame. Dropped
frames are likely to be the result of collisions or other unwanted signals. They are considered invalid. Jumbo frames are usually supported
by most Fast Ethernet and Gigabit Ethernet switches and NICs.
The figure shows each field in the Ethernet frame. Refer to the table for more information about the function of each field.
Ethernet Frame Fields
64-1518 bytes
8 bytes 6 bytes 6 bytes 2 bytes 46-1500 bytes 4 bytes
Preamble and Destination MAC Source MAC Type / Length | |) oe


## Bagian 11
<!-- 2026-12-05 22:23:58 -->

The figure shows each field in the Ethernet frame. Refer to the table for more information about the function of each field.
Ethernet Frame Fields
64-1518 bytes
8 bytes 6 bytes 6 bytes 2 bytes 46-1500 bytes 4 bytes
Preamble and Destination MAC Source MAC Type / Length FCS
SFD Address Address
w  —
Ethernet Frame Fields Detail
Field Description
Preamble and The Preamble (7 bytes) and Start Frame Delimiter (SFD), also called the Start of Frame (1 byte), fields are used
StartF for synchronization between the sending and receiving devices. These first eight bytes of the frame are used to
ar "rame get the attention of the receiving nodes. Essentially, the first few bytes tell the receivers to get ready to receive
Delimiter Fields
a new frame.
This 6-byte field is the identifier for the intended recipient. As you will recall, this address is used by Layer 2 to


## Bagian 12
<!-- 2026-12-05 22:24:07 -->

Ethernet Frame Fields Detail
Field Description
Preamble and The Preamble (7 bytes) and Start Frame Delimiter (SFD), also called the Start of Frame (1 byte), fields are used
Start Frame for synchronization between the sending and receiving devices. These first eight bytes of the frame are used to
_ . get the attention of the receiving nodes. Essentially, the first few bytes tell the receivers to get ready to receive
Delimiter Fields
a new frame.
This 6-byte field is the identifier for the intended recipient. As you will recall, this address is used by Layer 2 to
Destination MAC assist devices in determining if a frame is addressed to them. The address in the frame is compared to the
Address Field MAC address in the device. If there is a match, the device accepts the frame. Can be a unicast, multicast or
broadcast address.
Source MAC . . . ae .
Address Field This 6-byte field identifies the originating NIC or interface of the frame.
This 2-byte field identifies the upper layer protocol encapsulated in the Ethernet frame. Common values are, in
Type / Length hexadecimal, 0x800 for IPv4, Ox86DD for IPv6 and 0x806 for ARP.
Note: You may also see this field referred to as EtherType, Type, or Length.
This field (46 - 1500 bytes) contains the encapsulated data from a higher layer, which is a generic Layer 3 PDU,
Data Field or more commonly, an IPv4 packet. All frames must be at least 64 bytes long. If a small packet is encapsulated,
additional bits called a pad are used to increase the size of the frame to this minimum size.
The Frame Check Sequence (FCS) field (4 bytes) is used to detect errors in a frame. It uses a cyclic
redundancy check (CRC). The sending device includes the results of a CRC in the FCS field of the frame. The


## Bagian 13
<!-- 2026-12-05 22:24:10 -->

This 6-byte field is the identifier for the intended recipient. As you will recall, this address is used by Layer 2 to
Destination MAC assist devices in determining if a frame is addressed to them. The address in the frame is compared to the
Address Field MAC address in the device. If there is a match, the device accepts the frame. Can be a unicast, multicast or
broadcast address.
hones bid This 6-byte field identifies the originating NIC or interface of the frame.
This 2-byte field identifies the upper layer protocol encapsulated in the Ethernet frame. Common values are, in
Type / Length hexadecimal, 0x800 for IPv4, Ox86DD for IPv6 and 0x806 for ARP.
Note: You may also see this field referred to as EtherType, Type, or Length.
This field (46 - 1500 bytes) contains the encapsulated data from a higher layer, which is a generic Layer 3 PDU,
Data Field or more commonly, an IPv4 packet. All frames must be at least 64 bytes long. If a small packet is encapsulated,
additional bits called a pad are used to increase the size of the frame to this minimum size.
The Frame Check Sequence (FCS) field (4 bytes) is used to detect errors in a frame. It uses a cyclic
redundancy check (CRC). The sending device includes the results of a CRC in the FCS field of the frame. The
Frame Check receiving device receives the frame and generates a CRC to look for errors. If the calculations match, no error
Sequence Field occurred. Calculations that do not match are an indication that the data has changed; therefore, the frame is
dropped. A change in the data could be the result of a disruption of the electrical signals that represent the
bits.
Lg . : ' “ — tu T
> Lu “
_ : |
4 | ‘ - . ® bs - 4a


## Bagian 14
<!-- 2026-12-05 22:24:18 -->

« @ >
Question 1
Which part of an Ethernet Frame uses a pad to increase the frame field to at least 64 bytes?
© _ Start of Frame Delimiter
© Data field
O Preamble
O  EtherType
1 of 7 Questions
Skip All Skip Question Submit
| > “ / | . "Ii
£ > :
Bi ‘ aa x bi rb


## Bagian 15
<!-- 2026-12-05 22:24:31 -->

< (a) @ >
Question 2
Which part of an Ethernet frame detects errors in the frame?
© Frame Check Sequence
(Start of Frame Delimiter
O Preamble
2 of 7 Questions
Skip All Skip Question Submit
, f Fa 4 - NN & —_ -
- - " , . -
. + an : f
( > 4 . : | . ~~ , = 1 Pd 4
_ hes "1 yi!
Mi : x . Pa


## Bagian 16
<!-- 2026-12-05 22:24:39 -->

< fa) [oo] & >
Question 3
Which part of an Ethernet Frame describes the higher-layer protocol that is encapsulated?
O  EtherType
O | Preamble
© Start of Frame Delimiter
O Frame Check Sequence
3 of 7 Questions
Skip All Skip Question Submit
L N x ~— S|
, Nu f 3


## Bagian 17
<!-- 2026-12-05 22:24:51 -->

« (ar) (az) (as) Kg >
Question 4
Which part of an Ethernet Frame notifies the receiver to get ready for a new frame?
© _ Data field
O | Preamble
© Start of Frame Delimiter
O Frame Check Sequence
4 of 7 Questions
Skip All Skip Question Submit
L N x ~— S|
, Nu f 3


## Bagian 18
<!-- 2026-12-05 22:25:19 -->

Ki " - ~ - Oe r
| , S&S, = Pa f P4 + 4
| | - | ° > , al
| iD a 1. a . 4 | PJ
K Jar) faz) |a3| Jaa KI >
Question 5
Which data link sublayer controls the network interface through software drivers?
O uc
O MAC
5 of 7 Questions
Skip All Skip Question Submit
LD) Et BM See ae eee eel Nu Eee


## Bagian 19
<!-- 2026-12-05 22:25:26 -->

hz. Re Besa eee
< (an) (az (as) (as) (as) [os] Bi ?
Question 7
What is a function of the MAC sublayer? (Choose three.)
oO Controls access to the media
oO Communicates between software at the upper layers and the device hardware at the lower layers
oO Allows multiple Layer 3 protocols to use the same network interface and media
oO Uses CSMA/CD or CSMA/CA to support Ethernet technology
oO Checks for errors in received bits
7 of 7 Questions
Skip All Skip Question Submit
BD) EE BE Pee ee eee eee ng TER Eee


## Bagian 20
<!-- 2026-12-05 22:25:29 -->

« (an) (ae) (as) (aa) (ae) (os >
Question 6
Which data link sublayer works with the upper layers to add application information for delivery of data to higher level protocols?
O uc
| © MAC ,
6 of 7 Questions
rk. F i <( B


## Bagian 21
<!-- 2026-12-05 22:25:33 -->

< [a1] (az) (as) (as) (as) [a5] & ?
Question 7
What is a function of the MAC sublayer? (Choose three.)
oO Controls access to the media
oO Communicates between software at the upper layers and the device hardware at the lower layers
oO Allows multiple Layer 3 protocols to use the same network interface and media
oO Uses CSMA/CD or CSMA/CA to support Ethernet technology
oO Checks for errors in received bits
7 of 7 Questions
Skip All Skip Question Submit
L N x ~~ S|
: “1. | jy


## Bagian 22
<!-- 2026-12-05 22:25:52 -->

< loe) (cr) Peres ?
Question 7
What is a function of the MAC sublayer? (Choose three.)
Controls access to the media
Communicates between software at the upper layers and the device hardware at the lower layers


## Bagian 23
<!-- 2026-12-05 22:26:52 -->

< loe) (cr) Peres ?
Question 7
What is a function of the MAC sublayer? (Choose three.)
Allows multiple Layer 3 protocols to use the same network interface and media
Controls access to the media


## Bagian 24
<!-- 2026-12-05 22:27:04 -->

< _ResutPage ?
Question 2
Which part of an Ethernet frame detects errors in the frame?
Frame Check Sequence
Preamble


## Bagian 25
<!-- 2026-12-05 22:27:39 -->

| an Pn eed ee . / |
te = "3 -® 1
7.1.6 Lab - Use Wireshark to Examine Ethernet Frames
In this lab, you will complete the following objectives:
+ Part 1: Examine the Header Fields in an Ethernet II Frame
+ Part 2: Use Wireshark to Capture and Analyze Ethernet Frames
| B Use Wireshark to Examine Ethernet Frames |


## Bagian 26
<!-- 2026-12-05 22:27:42 -->

= 2 eS ae
Lab - Use Wireshark to Examine Ethernet Frames Topology
4 Default
5 Gateway
~
Internet Ah pc
Router
| o
Objectives
Part 1: Examine the Header Fields in an Ethernet Il Frame
Part 2: Use Wireshark to Capture and Analyze Ethernet Frames
Background / Scenario
When upper layer protocols communicate with each other, data flows down the Open Systems
Interconnection (OSI) layers and is encapsulated into a Layer 2 frame. The frame composition is dependent
on the media access type. For example, if the upper layer protocols are TCP and IP and the media access is
Ethernet, then the Layer 2 frame encapsulation will be Ethernet II. This is typical for a LAN environment.
When learning about Layer 2 concepts, it is helpful to analyze frame header information. In the first part of this
lab, you will review the fields contained in an Ethernet II frame. In Part 2, you will use Wireshark to capture
and analyze Ethernet II frame header fields for local and remote traffic.
Required Resources
e 1 PC (Windows with internet access and with Wireshark installed)
Instructions
Part 1: Examine the Header Fields in an Ethernet II Frame
In Part 1, you will examine the header fields and content in an Ethernet II frame. A Wireshark capture will be
used to examine the contents in those fields.
Step 1: Review the Ethernet II header field descriptions and lengths.
Destination Source Frame
Preamble Address Address Type Data FCS


## Bagian 27
<!-- 2026-12-05 22:27:45 -->

SF a wv SS "NP
Organize v New folder Ov @
Lab - Use Wire ny Gallery Today
~
BM Desktop f
Vid
Int Na Downloads 4 "eco
v Earlier this week
j 5 Documents 4
PR Pictures f LS - va
Objectives
Part 1: Examine th’ UD Music | Music Compresse PDF Documents Gambar Cisco
Part 2: Use Wiresh Ed Videos é
v Last week
When upper layer p ‘ Ie (* ww
Interconnection (OS Seveias type || POF File (pdf)
on the media acces}
Ethernet, then the L
When learning abou
lab, you will reviewi A Hide Folders Cancel
and analyze Ethern
Required Resources
e 1 PC (Windows with internet access and with Wireshark installed)
Instructions
Part 1: Examine the Header Fields in an Ethernet II Frame
In Part 1, you will examine the header fields and content in an Ethernet II frame. A Wireshark capture will be
used to examine the contents in those fields.
Step 1: Review the Ethernet II header field descriptions and lengths.
Destination Source Frame
Preamble Address Address Type Data FCS


## Bagian 28
<!-- 2026-12-05 22:27:53 -->

| an Pn oe ee . 77 |
te = "3 -® 1
7.1.6 Lab - Use Wireshark to Examine Ethernet Frames
In this lab, you will complete the following objectives:
+ Part 1: Examine the Header Fields in an Ethernet II Frame
+ Part 2: Use Wireshark to Capture and Analyze Ethernet Frames
B Use Wireshark to Examine Ethernet Frames


## Bagian 29
<!-- 2026-12-05 22:28:19 -->

7.2.1 MAC Address and Hexadecimal
In networking, IPv4 addresses are represented using the decimal base ten number system and the binary base 2 number system. IPv6
addresses and Ethernet addresses are represented using the hexadecimal base sixteen number system. To understand hexadecimal, you
must first be very familiar with binary and decimal.
The hexadecimal numbering system uses the numbers 0 to 9 and the letters A to F.
An Ethernet MAC address consists of a 48-bit binary value. Hexadecimal is used to identify an Ethernet address because a single
hexadecimal digit represents four binary bits. Therefore, a 48-bit Ethernet MAC address can be expressed using only 12 hexadecimal
values.
The figure compares the equivalent decimal and hexadecimal values for binary 0000 to 1111.
Decimal and Binary Equivalents of 0 to F Hexadecimal
Decimal Binary Hexadecimal
|| | || |
0010 Pp
| | | | |
|. Ps
rr | es | | ya.


## Bagian 30
<!-- 2026-12-05 22:28:23 -->

Decimal and Binary Eguivalents of 0 to F Hexadecimal
Decimal | Binary | Hexadecimal

| | || || |

| oon | 2 oi

| | | | |

| com

| | | | |

pt | toro

| | | | |

| 00 — |
| | |

os | | pO


## Bagian 31
<!-- 2026-12-05 22:28:28 -->

| | | | |
| |
| | |
Lo 3 por po
Given that 8 bits (one byte) is a common binary grouping, binary 00000000 to 11111111 can be represented in hexadecimal as the range
00 to FF, as shown in the next figure.
Selected Decimal, Binary, and Hexadecimal Equivalents
Decimal | Binary | Hexadecimal
|
a ae FS n00 1010 rT) aa


## Bagian 32
<!-- 2026-12-05 22:28:30 -->

Selected Decimal, Binary, and Hexadecimal Eguivalents
Decimal | Binary | Hexadecimal


## Bagian 33
<!-- 2026-12-05 22:28:34 -->

| | |
[aw S—C«& 0100 0000 40
| | |
| | |
| |
| |
| | | |
Lon oo oo $$
When using hexadecimal, leading zeroes are always displayed to complete the 8-bit representation. For example, in the table, the binary
value 0000 1010 is shown in hexadecimal as OA.
Hexadecimal numbers are often represented by the value preceded by Ox (e.g., 0x73) to distinguish between decimal and hexadecimal
values in documentation.
Hexadecimal may also be represented by a subscript 16, or the hex number followed by an H (e.g., 73H).
You may have to convert between decimal and hexadecimal values. If such conversions are required, convert the decimal or hexadecimal
value to binary, and then to convert the binary value to either decimal or hexadecimal as appropriate.
| “17 £ i. KU » ha » a : . Teen La . j
| Ta . 4 '
3 | - » + 1 . . . -
. . ‘ an
CTOs Wa « < ai) ai, f ,


## Bagian 34
<!-- 2026-12-05 22:28:38 -->

7.2.2 Ethernet MAC Address
In an Ethernet LAN, every network device is connected to the same, shared media. The MAC address is used to identify the physical
source and destination devices (NICs) on the local network segment. MAC addressing provides a method for device identification at the
data link layer of the OSI model.
An Ethernet MAC address is a 48-bit address expressed using 12 hexadecimal digits, as shown in the figure. Because a byte eguals 8
bits, we can also say that a MAC address is 6 bytes in length.
111700 «1917720 «1979770 197977201977) 1997720 ITN 111 o 1111 1111 1111 1111 = 48 bits
Lis Es ES ES OE Ee EE EE EE ES HC tt -
Byte Byte Byte Byte Byte Byte = 6 bytes
All MAC addresses must be unique to the Ethernet device or Ethernet interface. To ensure this, all vendors that sell Ethernet devices must
register with the IEEE to obtain a unique 6 hexadecimal (i.e., 24-bit or 3-byte) code called the organizationally unique identifier (OUI).
When a vendor assigns a MAC address to a device or Ethernet interface, the vendor must do as follows:
. Use its assigned OUI as the first 6 hexadecimal digits.
. Assign a unique value in the last 6 hexadecimal digits.
Therefore, an Ethernet MAC address consists of a 6 hexadecimal vendor OUI code followed by a 6 hexadecimal vendor-assigned value,
as chawn in the finure


## Bagian 35
<!-- 2026-12-05 22:28:47 -->

All MAC addresses must be unigue to the Ethernet device or Ethernet interface. To ensure this, all vendors that sell Ethernet devices must
register with the IEEE to obtain a unigue 6 hexadecimal (i.e., 24-bit or 3-byte) code called the organizationally unigue identifier (OUI).
When a vendor assigns a MAC address to a device or Ethernet interface, the vendor must do as follows:

. Use its assigned OUI as the first 6 hexadecimal digits.

» Assign a unique value in the last 6 hexadecimal digits.
Therefore, an Ethernet MAC address consists of a 6 hexadecimal vendor OUI code followed by a 6 hexadecimal vendor-assigned value,
as shown in the figure.

Organizationally Unique Identifier (OUI) Vendor Assigned
11170019970 1999001997 19970-19910 1997 1997, 1991, NIAT 11171117

For example, assume that Cisco needs to assign a unique MAC address to a new device. The IEEE has assigned Cisco a OUI of 00-60-
2F. Cisco would then configure the device with a unique vendor code such as 3A-07-BC. Therefore, the Ethernet MAC address of that
device would be 00-60-2F-3A-07-BC.


## Bagian 36
<!-- 2026-12-05 22:28:51 -->

Organizationally Unique Identiner (UUI) vendor Assigned
1111.0 11770-1977, 177700 1997 19970 1777 1997-1797) TIII 1111 1111
ee ee ee SS eS
Byte Byte Byte Byte Byte Byte
For example, assume that Cisco needs to assign a unique MAC address to a new device. The IEEE has assigned Cisco a OUI of 00-60-
2F. Cisco would then configure the device with a unique vendor code such as 3A-07-BC. Therefore, the Ethernet MAC address of that
device would be 00-60-2F-3A-07-BC.
It is the responsibility of the vendor to ensure that none of its devices be assigned the same MAC address. However, it is possible for
duplicate MAC addresses to exist because of mistakes made during manufacturing, mistakes made in some virtual machine
implementation methods, or modifications made using one of several software tools. In any case, it will be necessary to modify the MAC
address with a new NIC or make modifications via software.
1 1 Pa - Ps |
J th s2 ie ba ~< SG a ~
; r wr 4, Km = ™ : , | ,
ie. / yr 1 si “ 1 . ag. San - | an ’ x
3 } : s ~ % ba a > =; -
| = ® x . »


## Bagian 37
<!-- 2026-12-05 22:28:55 -->

LA ee) 3S OC ee aa TT ku lak aa jamu oo oo ——w EEE EE eee

7.2.3 Frame Processing
Sometimes the MAC address is referred to as a burned-in address (BIA) because the address is hard coded into read-only memory
(ROM) on the NIC. This means that the address is encoded into the ROM chip permanently.
Note: On modern PC operating systems and NICs, it is possible to change the MAC address in software. This is useful when attempting
to gain access to a network that filters based on BIA. Consequently, filtering or controlling traffic based on the MAC address is no longer
as secure.
When the computer boots up, the NIC copies its MAC address from ROM into RAM. When a device is forwarding a message to an
Ethernet network, the Ethernet header includes these:

- Source MAC address - This is the MAC address of the source device NIC.

- Destination MAC address - This is the MAC address of the destination device NIC.
Click Play in the animation to view the frame forwarding process.


## Bagian 38
<!-- 2026-12-05 22:29:18 -->

Destination Address Source Address ote |

CC:CC:CC:CC:CC:CC AA:AA:AA:AA:AA:AA Encapsulated data
This is not addressed to
me. | shall ignore it.

a (4
This is not addressed to
me. | shall ignore it.
» LI


## Bagian 39
<!-- 2026-12-05 22:29:23 -->

When a NIC receives an Ethernet frame, it examines the destination MAC address to see if it matches the physical MAC address that is
stored in RAM. If there is no match, the device discards the frame. If there is a match, it passes the frame up the OSI layers, where the
de-encapsulation process takes place.
Note: Ethernet NICs will also accept frames if the destination MAC address is a broadcast or a multicast group of which the host is a
member.
Any device that is the source or destination of an Ethernet frame, will have an Ethernet NIC and therefore, a MAC address. This includes
workstations, servers, printers, mobile devices, and routers.
| y ~ ww ~ , ym |
U “TN = 3 S| Li “ 1 ao, a
| “1 Yi 5
| 1 | , ’ in —aamu a
| At r o = ~
: v - na « “— “sii ™ - , NG .»
ims. 1 a> i. sa “ . ~ 7S ™ 1 an .
| , | , s s1 ba Da : - gp
. . ‘ T=
Tos Ba « < Bi, “3 ‘ f ,
> * “ i


## Bagian 40
<!-- 2026-12-05 22:29:26 -->

7.2.4 Unicast MAC Address
In Ethernet, different MAC addresses are used for Layer 2 unicast, broadcast, and multicast communications.
A unicast MAC address is the unigue address that is used when a frame is sent from a single transmitting device to a single destination
device.
Click Play in the animation to view how a unicast frame is processed. In this example the destination MAC address and the destination IP
address are both unicast.
=) Server
7 IP: 192.168.1.200
“| MAC: 00-07-E9-42-AC-28
Source Host
IP: 192.168.1.5 B
MAC: 00-07-E9-63-CE-53 » HJ
coor 00-07-52 6S 192.168.1.5 192.168.1.200 | User Data | mater |


## Bagian 41
<!-- 2026-12-05 22:29:29 -->

=) Server
td IP: 192.168.1.200
“| MAC: 00-07-E9-42-AC-28
Source Host
IP: 192.168.1.5 B
MAC: 00-07-E9-63-CE-53 » Ad
00-07-E9-42- 00-07-E9-63- | .
AC-28 | CE-53 192.168.1.5 | 192.168.1.200 | User Data Trailer |
Dest MAC Source MAC A Source IP Dest IP A
| IP Packet |
Ethernet
Frame


## Bagian 42
<!-- 2026-12-05 22:29:52 -->

In the example shown in the animation, a host with IPv4 address 192.168.1.5 (source) reguests a web page from the server at IPv4
unicast address 192.168.1.200. For a unicast packet to be sent and received, a destination IP address must be in the IP packet header. A
corresponding destination MAC address must also be present in the Ethernet frame header. The IP address and MAC address combine to
deliver data to one specific destination host.
The process that a source host uses to determine the destination MAC address associated with an IPv4 address is known as Address
Resolution Protocol (ARP). The process that a source host uses to determine the destination MAC address associated with an IPv6
address is known as Neighbor Discovery (ND).
Note: The source MAC address must always be a unicast.
. ye - = 517 = ... si
| ty : 8 a a TA : Me a eae 59
" AA A TT t- “ |
Ta Ta © ~< , /
| g 2 t / -
£ Ce es “1 : | iy


## Bagian 43
<!-- 2026-12-05 22:29:55 -->

7.2.5 Broadcast MAC Address
An Ethernet broadcast frame is received and processed by every device on the Ethernet LAN. The features of an Ethernet broadcast are
as follows:
. Ithas a destination MAC address of FF-FF-FF-FF-FF-FF in hexadecimal (48 ones in binary).
- It is flooded out all Ethernet switch ports except the incoming port.
- [tis not forwarded by a router.
If the encapsulated data is an IPv4 broadcast packet, this means the packet contains a destination IPv4 address that has all ones (1s) in
the host portion. This numbering in the address means that all hosts on that local network (broadcast domain) will receive and process
the packet.
Click Play in the animation to view how a broadcast frame is processed. In this example the destination MAC address and destination IP
address are both broadcasts.
¥ Destination
Host Group
Source Host
IP: 192.168.1.5 B
MAC: 00-07-E9-63-CE-53 » ~|


## Bagian 44
<!-- 2026-12-05 22:30:00 -->

address are both broadcasts.

g Destination

Host Group

Source Host
IP: 192.168.1.5 B
MAC: 00-07-E9-63-CE-53 »
FF-FF-FF-FF- 00-07-E9-63- .
FF-FF CE-53 | 192.168.1.5 192.168.1.255 User Data Trailer
Dest MAC Source MAC A Source IP Dest IP A
| IP Packet |
Ethernet Frame


## Bagian 45
<!-- 2026-12-05 22:30:11 -->

Ethernet Frame
As shown in the animation, the source host sends an IPv4 broadcast packet to all devices on its network. The IPv4 destination address is
a broadcast address, 192.168.1.255. When the IPv4 broadcast packet is encapsulated in the Ethernet frame, the destination MAC
address is the broadcast MAC address of FF-FF-FF-FF-FF-FF in hexadecimal (48 ones in binary).
DHCP for IPv4 is an example of a protocol that uses Ethernet and IPv4 broadcast addresses.
However, not all Ethernet broadcasts carry an IPv4 broadcast packet. For example, ARP Reguests do not use IPv4, but the ARP message
is sent as an Ethernet broadcast.

1 “in | TP ? 4
y : ‘ Hy CR >~ si —
| “5 1 ) ™/ 1 ” 3 bd 1 © 2 nu Tapa ia "Ta = .

" | H » 1 s 7 » os
. . ‘ an
(re ! , " © 2, H5 PM


## Bagian 46
<!-- 2026-12-05 22:30:15 -->

7.2.6 Multicast MAC Address
An Ethernet multicast frame is received and processed by a group of devices on the Ethernet LAN that belong to the same multicast
group. The features of an Ethernet multicast are as follows:
- There is a destination MAC address of 01-00-5E when the encapsulated data is an IPv4 multicast packet and a destination MAC
address of 33-33 when the encapsulated data is an IPv6 multicast packet.
. There are other reserved multicast destination MAC addresses for when the encapsulated data is not IP, such as Spanning Tree
Protocol (STP) and Link Layer Discovery Protocol (LLDP).
+ It is flooded out all Ethernet switch ports except the incoming port, unless the switch is configured for multicast snooping.
- It is not forwarded by a router, unless the router is configured to route multicast packets.
If the encapsulated data is an IP multicast packet, the devices that belong to a multicast group are assigned a multicast group IP address.
The range of IPv4 multicast addresses is 224.0.0.0 to 239.255.255.255. The range of IPv6 multicast addresses begins with ff00::/8.
Because multicast addresses represent a group of addresses (sometimes called a host group), they can only be used as the destination
of a packet. The source will always be a unicast address.
As with the unicast and broadcast addresses, the multicast IP address requires a corresponding multicast MAC address to deliver frames
on a local network. The multicast MAC address is associated with, and uses addressing information from, the IPv4 or IPv6 multicast
address.
Click Play in the animation to view how a multicast frame is processed. In this example, the destination MAC address and destination IP
address are both multicasts.


## Bagian 47
<!-- 2026-12-05 22:30:19 -->

As with the unicast and broadcast addresses, the multicast IP address requires a corresponding multicast MAC address to deliver frames
on a local network. The multicast MAC address is associated with, and uses addressing information from, the IPv4 or IPv6 multicast
address.
Click Play in the animation to view how a multicast frame is processed. In this example, the destination MAC address and destination IP
address are both multicasts.
| Destination
Source Host B Host Group
IP: 192.168.1.5
MAC: 00-07-E9-63-CE-53 ” |
g
01-00-5E-00- 00-07-E9-63- .
00-c8 CE-53 192.168.1.5 224.0.0.200 User Data Trailer
Dest MAC Source MAC A Source IP Dest IP A
| IP Packet |
Ethernet Frame


## Bagian 48
<!-- 2026-12-05 22:30:50 -->

SF a wv SS ae 10.9 MB « 22 hours ago
. . : A
Lab - View Network Device MAC Addresses Plh donisadinscsay 5
Topology
PCA
S1 FO/6
rf
Addressing Table
Device Interface IP Address Subnet Mask

VLAN 1 192.168.1.2 255.255.255.0
Objectives

Part 1: Configure Devices and Verify Connectivity

Part 2: Display, Describe, and Analyze Ethernet MAC Addresses
Background / Scenario

Every device on an Ethernet LAN is identified by a Layer 2 MAC address. This address is assigned by the

manufacturer and stored in the firmware of the NIC. This lab will explore and analyze the components that

make up a MAC address, and how you can find this information on a switch and a PC.

You will cable the eguipment as shown in the topology. You will configure the switch and PC to match the

addressing table. You will verify your configurations by testing for network connectivity.

After the devices have been configured and network connectivity has been verified, you will use various

commands to retrieve information from the devices to answer questions about your network equipment.

Note: The switches used are Cisco Catalyst 2960s with Cisco IOS Release 15.2(2) (lanbasek9 image). Other

switches and Cisco IOS versions can be used. Depending on the model and Cisco IOS version, the

commands available and the output produced might vary from what is shown in the labs.

Note: Make sure that the switches have been erased and have no startup configurations. If you are unsure,

ask your instructor.
Required Resources

e 1 Switch (Cisco 2960 with Cisco IOS Release 15.2(2) lanbasek9 image or comparable)


## Bagian 49
<!-- 2026-12-05 22:30:55 -->

Be & ~ OW Pd p 7
| | | | | G r
i ,
‘ lt ‘ if . us 1 '. 4 » | £ |
ait < sj ° Pe. @ Ad
7.2.7 Lab - View Network Device MAC Addresses
In this lab, you will complete the following objectives:
- Part 1: Set Up the Topology and Initialize Devices
- Part 2: Configure Devices and Verify Connectivity
- Part 3: Display, Describe, and Analyze Ethernet MAC Addresses
B View Network Device MAC Addresses

