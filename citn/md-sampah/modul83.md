
## Bagian 1
<!-- 2026-12-13 17:12:25 -->

=< 8.3.1 Limitations of IPv4 CA SW |/@
8.3.1 Limitations of IPv4
IPv4 is still in use today. This topic is about IPv6, which will eventually replace IPv4. To better understand why you need to know the IPv6
protocol, it helps to know the limitations of IPv4 and the advantages of IPv6.
Through the years, additional protocols and processes have been developed to address new challenges. However, even with changes,
IPv4 still has three major issues:

+ IPv4 address depletion - IPv4 has a limited number of unique public addresses available. Although there are approximately 4 billion
IPv4 addresses, the increasing number of new IP-enabled devices, always-on connections, and the potential growth of less-
developed regions have increased the need for more addresses.

+ Lack of end-to-end connectivity - Network Address Translation (NAT) is a technology commonly implemented within IPv4
networks. NAT provides a way for multiple devices to share a single public IPv4 address. However, because the public IPv4 address
is shared, the IPv4 address of an internal network host is hidden. This can be problematic for technologies that require end-to-end
connectivity.

+ Increased network complexity - While NAT has extended the lifespan of IPv4 it was only meant as a transition mechanism to IPv6.
NAT in its various implementation creates additional complexity in the network, creating latency and making troubleshooting more
difficult.

| > ‘ ‘ © bes
» > ~


## Bagian 2
<!-- 2026-12-13 17:12:38 -->

=< 8.3.2 IPv6 Overview CA Hm @®
8.3.2 IPv6 Overview
In the early 1990s, the Internet Engineering Task Force (IETF) grew concerned about the issues with IPv4 and began to look for a
replacement. This activity led to the development of IP version 6 (IPv6). IPv6 overcomes the limitations of IPv4 and is a powerful
enhancement with features that better suit current and foreseeable network demands.
Improvements that IPv6 provides include the following:

+ Increased address space - IPv6 addresses are based on 128-bit hierarchical addressing as opposed to IPv4 with 32 bits.

+ Improved packet handling - The IPv6 header has been simplified with fewer fields.

+ Eliminates the need for NAT - With such a large number of public IPv6 addresses, NAT between a private IPv4 address anda
public IPv4 is not needed. This avoids some of the NAT-induced problems experienced by applications that require end-to-end
connectivity.

The 32-bit IPv4 address space provides approximately 4,294,967,296 unique addresses. IPv6 address space provides 340,282,366,920,
938,463,463,374,607,431,768,211,456, or 340 undecillion addresses. This is roughly equivalent to every grain of sand on Earth.
The figure provides a visual to compare the IPv4 and IPv6 address space.
IPv4 and IPv6 Address Space Comparison
umbar Name [Scene etaton
1 Thousand 1073 1,000
1 Million 10”6 1,000,000
1 Billion 10”9 1,000,000,000
1 Trillion 10*12 1,000,000,000,000
1 Quadrillion 10”15 1,000,000,000,000,000
1 Ouintillion 10*18 1,000,000,000,000,000,000


## Bagian 3
<!-- 2026-12-13 17:12:41 -->

=< 8.3.2 IPv6 Overview CA SW |/@
The figure provides a visual to compare the IPv4 and IPv6 address space.
IPv4 and IPv6 Address Space Comparison
1 Thousand 1073 1,000
1 Million 1016 1,000,000
1 Billion 10”9 1,000,000,000
1 Trillion 10°12 1,000,000,000,000
1 Ouadrillion 10*15 1,000,000,000,000,000
1 Quintillion 10°18 1,000,000,000,000,000,000
1 Sextillion 10”21 1,000,000,000,000,000,000,000
1 Septillion 10”24 1,000,000,000,000,000,000,000,000
1 Octillion 10°27 1,000,000,000,000,000,000,000,000,000
1 Nonillion 10°30 1,000,000,000,000,000,000,000,000,000,000
1 Decillion 10*33 1,000,000,000,000,000,000,000,000,000,000,000
1 Undecillion 10°36 1,000,000,000,000,000,000,000,000,000,000,000,000
Legend
Cc) There are 4 billion IPv4 addresses
Mm There are 340 undecillion IPv6 addresses


## Bagian 4
<!-- 2026-12-13 17:12:45 -->

=< 8.3.2 IPv6 Overview CA! BN  @® 7
1 Decillion 10°33 1,000,000,000,000,000,000,000,000,000,000,000
1 Undecillion 10°36 1,000,000,000,000,000,000,000,000,000,000,000,000
Legend
Cc) There are 4 billion IPv4 addresses
Cc) There are 340 undecillion IPv6 addresses
| DA > hs / 7
vA | “3 NA + .
i , . \ .. : "adi
\ Je } = . : " . —., 5
| | . | | , “ aw . «
. ( 1 1 \ , 5
LA. - -. - <.
| | ¥ .* - - Tag y SS 3
L 4 . = “Gg
Jap Cine) Ta Aa Na eee TZ ;
Cif a . ~ « P ita ia 4 1
- } - $ , % ! FN 2 :
> “ aa 3 - — 1 “


## Bagian 5
<!-- 2026-12-13 17:12:48 -->

=< 8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header CA SW |/@

8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header
One of the major design improvements of IPv6 over IPv4 is the simplified IPv6 header.
For example, the IPv4 header consists of a variable length header of 20 octets (up to 60 bytes if the Options field is used) and 12 basic
header fields, not including the Options field and Padding field.
For IPv6, some fields have remained the same, some fields have changed names and positions, and some IPv4 fields are no longer
required, as highlighted in the figure.
IPv4 Packet Header

| Byte 1 | Byte 2 | Byte 3 Byte 4

———— i i aa
— __
~~
Source Address
Destination Address


## Bagian 6
<!-- 2026-12-13 17:12:52 -->

=< 8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header CA SW |/@
TT __
Identification Fragment Offset
Source Address
Destination Address
Legend
oS - Fields name kept from IPv4 to IPv6
— - Name and position changed in IPv6
Cy) - Fields no longer required in IPv6.
The figure shows IPv4 packet header fields that were kept, moved, changed, as well as those that were not kept in the IPv6 packet header.
In contrast, the simplified IPv6 header shown the next figure consists of a fixed length header of 40 octets (largely due to the length of
the source and destination IPv6 addresses).
The IPv6 simplified header allows for more efficient processing of IPv6 headers.


## Bagian 7
<!-- 2026-12-13 17:12:56 -->

=< 8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header CA SW |/@
IT COMNUASL, UE SIMIPINISAO IPVO NEdUEr SNOWT! UE NEAL INJUrE CONSISIS OIL 4 IIXSU IENYUI NEdUET Ol 4U OCLEL (largely Que LO ule tengul Ol
the source and destination IPv6 addresses).
The IPv6 simplified header allows for more efficient processing of IPv6 headers.
IPv6 Packet Header
| Byte 1 Byte 2 Byte 3 Byte 4
ba OO ES :/920@000— EI OOOO
_
Payload Length Next Header Hop Limit
Source IP Address 40 bytes
Destination IP Address
Legend
OS - Fields name kept from IPv4 to IPv6
qa - Name and position changed in IPv6


## Bagian 8
<!-- 2026-12-13 17:12:59 -->

=< 8.3.3 IPv4 Packet Header Fields in the IPv6 Packet Header CA SW |/@
Source IP Address 40 bytes
Destination IP Address

Legend

OS - Fields name kept from IPv4 to IPv6

qa - Name and position changed in IPv6

— - Fields no longer required in IPv6

The figure shows the IPv4 packet header fields that were kept or moved along with the new IPv6 packet header fields.
~a 2, —— "4 .
; | »


## Bagian 9
<!-- 2026-12-13 17:13:03 -->

=< 8.3.4 IPv6 Packet Header CA SW |/@
8.3.4 IPv6 Packet Header
The IP protocol header diagram in the figure identifies the fields of an IPv6 packet.
Fields in the IPv6 Packet Header
| Byte 1 Byte 2 Byte 3 Byte 4
_e—_— OOO SS SOOO SO OO (“3
Traffic Class Flow Label
Payload Length Next Header Hop Limit
Source IP Address
40 Bytes
Destination IP Address
The fields in the IPv6 packet header include the following:
+ Version - This field contains 3 4-bit binary value set to 0110 that identifies this as an IP version 6 packet.
+ Traffic Class - This 8-bit field is equivalent to the IPv4 Differentiated Services (DS) field.


## Bagian 10
<!-- 2026-12-13 17:13:08 -->

=< 8.3.4 IPv6 Packet Header CA SN @ 7
Source IP Address
40 Bytes
Destination IP Address
The fields in the IPv6 packet header include the following:

« Version - This field contains a 4-bit binary value set to 0110 that identifies this as an IP version 6 packet.

+ Traffic Class - This 8-bit field is equivalent to the IPv4 Differentiated Services (DS) field.

« Flow Label - This 20-bit field suggests that all packets with the same flow label receive the same type of handling by routers.

« Payload Length - This 16-bit field indicates the length of the data portion or payload of the IPv6 packet. This does not include the length of the IPv6 header,
which is a fixed 40-byte header.

« Next Header - This 8-bit field is equivalent to the IPv4 Protocol field. It indicates the data payload type that the packet is carrying, enabling the network layer to
pass the data to the appropriate upper-layer protocol.

« Hop Limit - This 8-bit field replaces the IPv4 TTL field. This value is decremented by a value of 1 by each router that forwards the packet. When the counter
reaches 0, the packet is discarded, and an ICMPv6 Time Exceeded message is forwarded to the sending host,. This indicates that the packet did not reach its
destination because the hop limit was exceeded. Unlike IPv4, IPv6 does not include an IPv6 Header Checksum, because this function is performed at both the
lower and upper layers. This means the checksum does not need to be recalculated by each router when it decrements the Hop Limit field, which also improves
network performance.

« Source IPv6 Address - This 128-bit field identifies the IPv6 address of the sending host.

« Destination IPv6 Address - This 128-bit field identifies the IPv6 address of the receiving host.

An IPv6 packet may also contain extension headers (EH), which provide optional network layer information. Extension headers are
optional and are placed between the IPv6 header and the payload. EHs are used for fragmentation, security, to support mobility and
more.


## Bagian 11
<!-- 2026-12-13 17:13:14 -->

=< 8.3.5 Video - Sample IPv6 Headers in Wireshark CA SW |/@
8.3.5 Video - Sample IPv6 Headers in Wireshark
Click Play in the figure to view a demonstration of examining IPv6 headers in a Wireshark capture.
Video - Sample IPv6 Headers in Wireshark
This video will cover the following:
- IPv6 Ethernet packets in Wireshark
- The control information
- The difference between pac


## Bagian 12
<!-- 2026-12-13 17:13:54 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet CA BN @® 7
Zt MI 0. Mayat sai ETS. 8 Thee jawa eee
<@ >

Question 1
Which three options are major issues associated with IPv4? (Choose three.)

0 Lack of end-to-end connectivity

0 Connections always active

0 Increased network complexity and Internet routing table expansion

0 IP address depletion

0 Global and political boundaries

0 Too many IPv4 addresses available

1 of 4 Questions
Skip All Skip Question Submit


## Bagian 13
<!-- 2026-12-13 17:14:08 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet CA SW |/@
— 5 MI 0. Mayat 239" 8 1 ETS. 1." www jawa eee
< [a| & >
Question 2
Which two options are improvements provided by IPv6 as compared to IPv4? (Choose two.)
0 Header supports additional fields for complex packets
0 Uses a simpler header to provide improved packet handling
0 Supports class-based networks
0 Increased the IP address space
0 __ Standardizes the use of NAT
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-12-13 17:14:25 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet CA SW |/@
— 5 MI 0. Mayat 239" 8 1 ETS. 1." www jawa eee
NN »
Question 3
Which is true of the IPv6 header?
0 #tcontains 8 header fields.
0 itconsists of 40 octets.
0 itconsists of 20 octets.
0 itcontains 12 header fields.
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-13 17:14:42 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet e Q By EN @ al
Zt MI 0. Mayat sai ETS. 8 Thee jawa eee
< Ja) le & >
Question 3
Which is true of the IPv6 header?
| It contains 8 header fields. N
0 itconsists of 40 octets.
0 itconsists of 20 octets.
0 itcontains 12 header fields.
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-13 17:14:56 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet CA SW |/@
— 5 MI 0. Mayat 239" 8 1 ETS. 1." www jawa eee
€ Jar} {a2} jas laa! >
Question 4
Which is true of the IPv6 packet header?
O The Version field identifies the next header.
O The Source and Destination IPv6 addresses change while travelling from source to destination.
O The Hop Limit field replaces the IPv4 Time to Live field.
O The Time to Live field replaces the DiffServ field.
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-12-13 17:15:10 -->

=< 8.3.6 Check Your Understanding - IPv6 Packet CA SW |/@
— 5 MI 0. Mayat 239" 8 1 ETS. 1." www jawa eee
« Jan) (ae) (as) (as) MAN >
100%
You have scored 100%.
Congratulations, you have passed the exam.

