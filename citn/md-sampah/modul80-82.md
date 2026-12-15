
## Bagian 1
<!-- 2026-12-13 14:25:57 -->

=< 8.0.1 Why should | take this module? CA SW |/@

8.0.1 Why should I take this module?
Welcome to Network Layer!
By now you may have noticed that the modules in this course are progressing from the bottom up through the OSI model layers. At the
network layer of the OSI model, we introduce you to communication protocols and routing protocols. Say you want to send an email to a
friend who lives in another city, or even another country. This person is not on the same network as you. A simple switched network
cannot get your message any further than the end of your own network. You need some help to keep this message moving along the path
to your friend’s end device. To send an email (a video, or a file, etc.) to anyone who is not on your local network, you must have access to
routers. To access routers, you must use network layer protocols. To help you visualize these processes, this module contains two
Wireshark activities. Enjoy!

li \ 1 Dee a NN x 3

VER - “ : . Pi : — 1

| | « | 4 1 “ “ . Ss

| 1 | \ a - aa, -

| f | or si

1 ' | a = - ~ ~ 4

J ; r wir a “Ng = ow ™ » : | 4
~ 5 ~ 8
| 1 £ a “ N » & 8 > ee a! | % e ,
| Nag sa ,. » "ae j . r , |
t ‘ + . - ~
> " | | i j
, . V : h


## Bagian 2
<!-- 2026-12-13 14:26:01 -->

=< 8.0.2 What will | learn to do in this module? CA SW |/@
8.0.2 What will | learn to do in this module?
Module Title: Network Layer
Module Objective: Explain how routers use network layer protocols and services to enable end-to-end connectivity.
Topic Title Topic Objective
Network Layer Characteristics Explain how the network layer uses IP protocols for reliable communications.
IPv4 Packet Explain the role of the major header fields in the IPv4 packet.
IPv6 Packet Explain the role of the major header fields in the IPv6 packet.
How a Host Routes Explain how network devices use routing tables to direct packets to a destination network.
Router Routing Tables Explain the function of fields in the routing table of a router.


## Bagian 3
<!-- 2026-12-13 14:26:09 -->

=< 8.1.1 The Network Layer CA BN @®

8.1.1 The Network Layer
The network layer, or OSI Layer 3, provides services to allow end devices to exchange data across networks. As shown in the figure, IP
version 4 (IPv4) and IP version 6 (IPv6) are the principle network layer communication protocols. Other network layer protocols include
routing protocols such as Open Shortest Path First (OSPF) and messaging protocols such as Internet Control Message Protocol (ICMP).
Network Layer Protocols

- Network - Internet Protocol version 4 (IPv4)

+ Internet Protocol version 6 (IPv6)


## Bagian 4
<!-- 2026-12-13 14:26:18 -->

=< 8.1.1 The Network Layer CA SW |/@
- Network - Internet Protocol version 4 (IPv4)
+ Internet Protocol version 6 (IPv6)
To accomplish end-to-end communications across network boundaries, network layer protocols perform four basic operations:

« Addressing end devices - End devices must be configured with a unique IP address for identification on the network.

+ Encapsulation - The network layer encapsulates the protocol data unit (PDU) from the transport layer into a packet. The
encapsulation process adds IP header information, such as the IP address of the source (sending) and destination (receiving) hosts.
The encapsulation process is performed by the source of the IP packet.

+ Routing - The network layer provides services to direct the packets to a destination host on another network. To travel to other
networks, the packet must be processed by a router. The role of the router is to select the best path and direct packets toward the
destination host in a process known as routing. A packet may cross many routers before reaching the destination host. Each router
a packet crosses to reach the destination host is called a hop.

+ De-encapsulation - When the packet arrives at the network layer of the destination host, the host checks the IP header of the
packet. If the destination IP address within the header matches its own IP address, the IP header is removed from the packet. After
the packet is de-encapsulated by the network layer, the resulting Layer 4 PDU is passed up to the appropriate service at the
transport layer. The de-encapsulation process is performed by the destination host of the IP packet.

Unlike the transport layer (OSI Layer 4), which manages the data transport between the processes running on each host, network layer
communication protocols (i.e., IPv4 and IPv6) specify the packet structure and processing used to carry the data from one host to another
host. Operating without regard to the data carried in each packet allows the network layer to carry packets for multiple types of


## Bagian 5
<!-- 2026-12-13 14:26:25 -->

=< 8.1.1 The Network Layer CA SW |/@

MAP AYLA UP TUMALUN PLN IP NA MY UNG MLLUN UU OK Ur UAN PUMNL

Unlike the transport layer (OSI Layer 4), which manages the data transport between the processes running on each host, network layer

communication protocols (i.e., IPv4 and IPv6) specify the packet structure and processing used to carry the data from one host to another

host. Operating without regard to the data carried in each packet allows the network layer to carry packets for multiple types of

communications between multiple hosts.

Click Play in the figure to view an animation that demonstrates the exchange of data.

ja) y=

(ema UE Pem UE
k01
—t- — vs
SS LL
em An
ama Pata
SPS \


## Bagian 6
<!-- 2026-12-13 14:26:42 -->

=< 8.1.1 The Network Layer CA SW |/@
Click Play in the figure to view an animation that demonstrates the exchange of data.
192.168.32.11 Ge 192.168.36.5
Addressing
a
; = J
Css)
Network layer protocols forward transport layer PDUs between hosts.


## Bagian 7
<!-- 2026-12-13 14:27:06 -->

=< 8.1.2 IP Encapsulation CA SW |/@
8.1.2 IP Encapsulation
IP encapsulates the transport layer (the layer just above the network layer) segment or other data by adding an IP header. The IP header
is used to deliver the packet to the destination host.
The figure illustrates how the transport layer PDU is encapsulated by the network layer PDU to create an IP packet.
Transport Layer Encapsulation Segment Header Ng
IP Header
Network Layer PDU
IP Packet
The process of encapsulating data layer by layer enables the services at the different layers to develop and scale without affecting the


## Bagian 8
<!-- 2026-12-13 14:27:10 -->

=< 8.1.2 IP Encapsulation CA SW |/@
an [|
LL
Network Layer PDU
IP Packet
The process of encapsulating data layer by layer enables the services at the different layers to develop and scale without affecting the
other layers. This means the transport layer segments can be readily packaged by IPv4 or IPv6 or by any new protocol that might be
developed in the future.
The IP header is examined by Layer 3 devices (i.e., routers and Layer 3 switches) as it travels across a network to its destination. It is
important to note, that the IP addressing information remains the same from the time the packet leaves the source host until it arrives at
the destination host, except when translated by the device performing Network Address Translation (NAT) for IPv4.
Note: NAT is discussed in later modules.
Routers implement routing protocols to route packets between networks. The routing performed by these intermediary devices examines
the network layer addressing in the packet header. In all cases, the data portion of the packet, that is, the encapsulated transport layer
PDU or other data, remains unchanged during the network layer processes.
| MS er ah |
| j 1 ‘ - > a a” * ~~ > TAN <=. aX
i; ! ' ga Tt” 5 a NN — Ta .
/ ~ » San ™ : MM
= f 'A ? 4 ‘* <5 a |
‘ » * a
Pa } & 1 , » Ja: . 7 |
(4 , ‘ © “3 ba | “il
| > _ , j . : ,
| Pi > & < 7 f .


## Bagian 9
<!-- 2026-12-13 14:27:14 -->

=< 8.1.3 Characteristics of IP CA! Dm @®
8.1.3 Characteristics of IP
IP was designed as a protocol with low overhead. It provides only the functions that are necessary to deliver a packet from a source toa
destination over an interconnected system of networks. The protocol was not designed to track and manage the flow of packets. These
functions, if required, are performed by other protocols at other layers, primarily TCP at Layer 4.
These are the basic characteristics of IP:
+ Connectionless - There is no connection with the destination established before sending data packets.
+ Best Effort - IP is inherently unreliable because packet delivery is not guaranteed.
+ Media Independent - Operation is independent of the medium (i.e., copper, fiber-optic, or wireless) carrying the data.
4 : r 3 - - | bat” os ts 9 j
h J : L is = » sik & = ~ La - tut £ » 4
r / . = hn ~ ~~ “ag
Cl a » 4 a>. 8 8=—S . “ATT Sh ,
. ‘ ‘ " — F, _
ie . ' ' © bs “ly, 7 » ~~
> » | 7 is


## Bagian 10
<!-- 2026-12-13 14:27:17 -->

=< 8.1.4 Connectionless CA BWG

8.1.4 Connectionless
IP is connectionless, meaning that no dedicated end-to-end connection is created by IP before data is sent. Connectionless
communication is conceptually similar to sending a letter to someone without notifying the recipient in advance. The figure summarizes
this key point.
Connectionless - Analogy

Mail box

=
Letter a Letter
©
A letter is sent.

Connectionless data communications work on the same principle. As shown in the figure, IP requires no initial exchange of control
information to establish an end-to-end connection before packets are forwarded.


## Bagian 11
<!-- 2026-12-13 14:27:24 -->

=< 8.1.4 Connectionless CA SW |/@
Connectionless data communications work on the same principle. As shown in the figure, IP requires no initial exchange ot control
information to establish an end-to-end connection before packets are forwarded.
Connectionless - Network
SS
» =)
A packet is sent.
1 ra =
- .
pel. te < ae a) #
(A © i: ae te bg ,
Vj Je > “ : ° - -—
WY “4 Fe 3
’ 5
f ma se NG
| J ! > 7 . = ~ NG =“
> + af. * = Re ba »
/ : ~ ve c ~, -. NN a 1 :

Cif 1 . ~ « s ma PN ™ 4 3
eo

’ | - s " ‘ ba FN He.

> “ J3 - —


## Bagian 12
<!-- 2026-12-13 14:27:28 -->

=< 8.1.5 Best Effort CA SW |/@
8.1.5 Best Effort
IP also does not require additional fields in the header to maintain an established connection. This process greatly reduces the overhead
of IR However, with no pre-established end-to-end connection, senders are unaware whether destination devices are present and
functional when sending packets, nor are they aware if the destination receives the packet, or if the destination device is able to access
and read the packet.
The IP protocol does not guarantee that all packets that are delivered are, in fact, received. The figure illustrates the unreliable or best-
effort delivery characteristic of the IP protocol.
2 2
p Packet Mp Packet
7 — \ a
PA N /
; /
7 ~ | 7
P Packe MP Pac
/ / =
"4 Y
“4
Pac
1—


## Bagian 13
<!-- 2026-12-13 14:27:31 -->

=< 8.1.5 Best Effort CA SW |/@
anu rcau ure paunct.
The IP protocol does not guarantee that all packets that are delivered are, in fact, received. The figure illustrates the unreliable or best-
effort delivery characteristic of the IP protocol.
7 ~~
a,
= 7 > g
iia a |
a a
| = Fen
Pu
Haa
|
P Packe
Packets are routed through the Some Packets may be lost en route
network guickly
As an unreliable network layer protocol, IP does not guarantee that all sent packets will be received. Other protocols manage the process of tracking packets and
ensuring their delivery.


## Bagian 14
<!-- 2026-12-13 14:27:39 -->

=< 8.1.5 Best Effort CA! BN  @® 7
u y
Packets are routed through the Some Packets may be lost en route
network guickly
As an unreliable network layer protocol, IP does not guarantee that all sent packets will be received. Other protocols manage the process of tracking packets and
ensuring their delivery.
Le Pj | 1 , ¢ (a . i MN
; Wig ie ° "| NN Ll ST Ha = y P, BN
4 | 4 ta 3 . * a PP. 1
TA. an - fe e © . f TP 4
1 Ta a ae Lean Been Ban — LJ . ; 4 yf 7 ;
a’. 4 A ‘ . r : is ;
| ; > , 4 @ , -.. " J “4 1
Pl Ae > 2 - JF ja
/ | \; é | a
1 | e
i " . — .
"rd " , a
8.1.6 Media Independent
Unreliahle means that IP dnes not have the canahilitv ta manane and recover from indelivered ar cornint nackets This is hecarse while


## Bagian 15
<!-- 2026-12-13 14:27:43 -->

=< 8.1.6 Media Independent CA SW |/@
8.1.6 Media Independent
Unreliable means that IP does not have the capability to manage and recover from undelivered or corrupt packets. This is because while
IP packets are sent with information about the location of delivery, they do not contain information that can be processed to inform the
sender whether delivery was successful. Packets may arrive at the destination corrupted, out of seguence, or not at all. IP provides no
capability for packet retransmissions if errors occur.
If out-of-order packets are delivered, or packets are missing, then applications using the data, or upper layer services, must resolve
these issues. This allows IP to function very efficiently. In the TCP/IP protocol suite, reliability is the role of the TCP protocol at the
transport layer.
IP operates independently of the media that carry the data at lower layers of the protocol stack. As shown in the figure, IP packets can be
communicated as electronic signals over copper cable, as optical signals over fiber, or wirelessly as radio signals.
Optical Fiber
Copper Serial : | : Copper Ethernet
' '


## Bagian 16
<!-- 2026-12-13 14:27:47 -->

=< 8.1.6 Media Independent CA BWG
transport layer.
IP operates independentiy of the media that carry the data at lower layers of the protocol stack. As shown in the figure, IP packets can be
communicated as electronic signals over copper cable, as optical signals over fiber, or wirelessly as radio signals.
Optical Fiber
Copper Serial Copper Ethernet
Copper Ethernet Wireless
= XO A/ ) P, XK =
° |
IP packets can travel over different media.


## Bagian 17
<!-- 2026-12-13 14:27:51 -->

=< 8.1.6 Media Independent CA SW |/@
Optical Fiber
Copper Serial Copper Ethernet
Copper Ethernet Wireless
1 x» x) @ X OO
| |
IP packets can travel over different media.

The OSI data link layer is responsible for taking an IP packet and preparing it for transmission over the communications medium. This
means that the delivery of IP packets is not limited to any particular medium.
There is, however, one major characteristic of the media that the network layer considers: the maximum size of the PDU that each
medium can transport. This characteristic is referred to as the maximum transmission unit (MTU). Part of the control communication
between the data link layer and the network layer is the establishment of a maximum size for the packet. The data link layer passes the
MTU value up to the network layer. The network layer then determines how large packets can be.


## Bagian 18
<!-- 2026-12-13 14:27:57 -->

=< 8.1.6 Media Independent CA! BN  @® 7
IP packets can travel over different media.
The OSI data link layer is responsible for taking an IP packet and preparing it for transmission over the communications medium. This
means that the delivery of IP packets is not limited to any particular medium.
There is, however, one major characteristic of the media that the network layer considers: the maximum size of the PDU that each
medium can transport. This characteristic is referred to as the maximum transmission unit (MTU). Part of the control communication
between the data link layer and the network layer is the establishment of a maximum size for the packet. The data link layer passes the
MTU value up to the network layer. The network layer then determines how large packets can be.
In some cases, an intermediate device, usually a router, must split up an IPv4 packet when forwarding it from one medium to another
medium with a smaller MTU. This process is called fragmenting the packet, or fragmentation. Fragmentation causes latency. IPv6 packets
cannot be fragmented by the router.

¥, = -

vA | . - TG

M Tr, | LN .? ,

Vj Jbt > > : Li “ — 1
| e | | ” _% ’

“ , -
. | 1 \ , oe 1
' Hh Ta. — NS =
| J , . er « “ “— = ™ “NX ~ a |
1 ‘ r ~ ai a > Bp » » “ .
/ ~ » a »' = |
5, 3 . s 3 8 AN 4 y
‘ » " * PF,

CTO x , , « . “75 A ;

| > » “ . : ,


## Bagian 19
<!-- 2026-12-13 14:28:02 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN @®
| | Ta Pd . j
4 - 4
} ‘ It | , ary "8, 2 wr $ “aan
ip >
Question 1
Which OSI layer sends segments to be encapsulated in an IPv4 or IPv6 packet?
© __ Data link layer
© Transport layer
O Session layer
O Network layer
1 of 4 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-12-13 14:28:14 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN @®
4 | ; | 1 4 "
} ‘ it | . ary "8, o wry $ “aa
| fi | ‘ q . ? 4 7 : |
< [a] @ >
Question 2
Which layer is responsible for taking an IP packet and preparing it for transmission over the communications medium?
© Physical layer
© Transport layer
O Data link layer
O Network layer
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-12-13 14:28:25 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN @®
h 4 | ; | 1 4 »
} ‘ it | . ary "8, o wry $ “aa
Vi 1g bed Fi * ; \
AN @ >
Question 3
What is the term for splitting up an IP packet when forwarding it from one medium to another medium with a smaller MTU?
O __ Serialization
© _ Fragmentation
O Segmentation
O Encapsulation
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 22
<!-- 2026-12-13 14:28:40 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN @®
4 | ; | 1 4 "
} ‘ it | . ary "8, o wry $ “aa
Vi 1g bed Fi * ; \
€ far} {a2} jas laa >
Question 4
Which delivery method does not guarantee that the packet will be delivered fully without errors?
© Media independent
© _ Connectionless
© _ Best effort
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 23
<!-- 2026-12-13 14:29:21 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN @®
h 4 | ; | 1 4 bd
| ‘ it | , ary "8, 2 wre $ “aa
Vi 1g bed Fi * ; \
ip >
Question 1
Which OSI layer sends segments to be encapsulated in an IPv4 or IPv6 packet?
© __ Data link layer
O session layer
O Network layer
| O Transport layer |
1 of 4 Questions
Skip All Skip Question Submit


## Bagian 24
<!-- 2026-12-13 14:29:23 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA SW |/@
| | -~ 3 : F
| ‘ it | , ary "8, 2 wre — “aa
v/ 1g bed Fi * ; \
a >
Question 1
Which OSI layer sends segments to be encapsulated in an IPv4 or IPv6 packet?
© __ Data link layer
O session layer
O Network layer
| © Transport layer
1 of 4 Questions


## Bagian 25
<!-- 2026-12-13 14:29:35 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA SW |/@
| | -~ 3 : F
| ‘ it | , ary "8, 2 wre — “aa
v/ 1g bed Fi * ; \
€ far} {a2} jas laa >
Question 4
Which delivery method does not guarantee that the packet will be delivered fully without errors?
© Media independent
| @ Best effort |
©  Connectionless
4 of 4 Ouestions


## Bagian 26
<!-- 2026-12-13 14:29:44 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA BN |@ 7
€ far} {a2} Jaa Jaa | ResultPage | >
Question 2
Which layer is responsible for taking an IP packet and preparing it for transmission over the communications medium?
Physical layer
Transport layer
Data link layer


## Bagian 27
<!-- 2026-12-13 14:30:03 -->

=< 8.1.7 Check Your Understanding - IP Characteristics CA SW |/@
ag”
< (an) (22) (os) (ae) ARSA >
You have scored 100%.
Congratulations, you have passed the exam.


## Bagian 28
<!-- 2026-12-13 14:30:11 -->

=< 8.2.1 IPv4 Packet Header CA! Dm @®
| : | ij 1 =e P3 4
| lt | , ary "8, o wre oe
: 4 f f | “1 nd : 1 ° A |
8.2.1 IPv4 Packet Header
IPv4 is one of the primary network layer communication protocols. The IPv4 packet header is used to ensure that this packet is delivered
to its next stop on the way to its destination end device.
An IPv4 packet header consists of fields containing important information about the packet. These fields contain binary numbers which
are examined by the Layer 3 process.
le “ ‘ . 7
1 \ ‘ , un. .
( 1 yi i
| 1 r 1 3 da 2. S 3 .
J : ge “a * we 1 . , ,
| / : ~~ -— . it» f
“ - . 1 5 " tu
Cus eA 4 4 e aa) na, = “NT ~~
. ~ . . 1 Ss - ,
> » | f 1 |


## Bagian 29
<!-- 2026-12-13 14:30:16 -->

=< 8.2.2 IPv4 Packet Header Fields CA SW |/@

8.2.2 IPv4 Packet Header Fields
The binary values of each field identify various settings of the IP packet. Protocol header diagrams, which are read left to right, and top
down, provide a visual to refer to when discussing protocol fields. The IP protocol header diagram in the figure identifies the fields of an
IPv4 packet.
Fields in the IPv4 Packet Header

| Byte 1 Byte 2 Byte 3 Byte 4

“Pepe OE
Header
Version Length Total Length
Identification Fragment Offset
_—
20 Bytes
Source IP Address


## Bagian 30
<!-- 2026-12-13 14:30:37 -->

=< 8.2.2 IPv4 Packet Header Fields CA SW |/@
| Lt bei Lyte = yeee me yee
Internet
Header
Version Length Total Length
Identification Flag Fragment Offset
Time-to-Live Protocol Header Checksum
20 Bytes
Source IP Address
Destination IP Address
Significant fields in the IPv4 header include the following:
+ Version - Contains 3 4-bit binary value set to 0100 that identifies this as an IPv4 packet.
- Differentiated Services or DiffServ (DS) - Formerly called the type of service (ToS) field, the DS field is an 8-bit field used to determine the priority of each
nacket Tho civ mact cinnifirant hite af the NiffServ field are the differantiatead canriras cada naint /NSCD) hite and the last tam hite are the evnlicit sannestian


## Bagian 31
<!-- 2026-12-13 14:30:42 -->

=< 8.2.2 IPv4 Packet Header Fields CA SN @ 7
Significant fields in the IPv4 header include the following:

« Version - Contains a 4-bit binary value set to 0100 that identifies this as an IPv4 packet.

- Differentiated Services or DiffServ (DS) - Formerly called the type of service (ToS) field, the DS field is an 8-bit field used to determine the priority of each
packet. The six most significant bits of the DiffServ field are the differentiated services code point (DSCP) bits and the last two bits are the explicit congestion
notification (ECN) bits.

+ Time to Live (TTL) - TTL contains an 8-bit binary value that is used to limit the lifetime of a packet. The source device of the IPv4 packet sets the initial TTL
value. It is decreased by one each time the packet is processed by a router. If the TTL field decrements to zero, the router discards the packet and sends an
Internet Control Message Protocol (ICMP) Time Exceeded message to the source IP address. Because the router decrements the TTL of each packet, the router
must also recalculate the Header Checksum.

« Protocol - This field is used to identify the next level protocol. This 8-bit binary value indicates the data payload type that the packet is carrying, which enables
the network layer to pass the data to the appropriate upper-layer protocol. Common values include ICMP (1), TCP (6), and UDP (17).

« Header Checksum - This is used to detect corruption in the IPv4 header.

« Source IPv4 Address - This contains a 32-bit binary value that represents the source IPv4 address of the packet. The source IPv4 address is always a unicast
address.

« Destination IPv4 Address - This contains a 32-bit binary value that represents the destination IPv4 address of the packet. The destination IPv4 address is a
unicast, multicast, or broadcast address.

The two most commonly referenced fields are the source and destination IP addresses. These fields identify where the packet is coming
from and where it is going. Typically, these addresses do not change while travelling from the source to the destination.

The Internet Header Length (IHL), Total Length, and Header Checksum fields are used to identify and validate the packet.

Other fields are used to reorder a fragmented packet. Specifically, the IPv4 packet uses Identification, Flags, and Fragment Offset fields to


## Bagian 32
<!-- 2026-12-13 14:30:47 -->

=< 8.2.2 IPv4 Packet Header Fields CA SN @ 7
© (me tO Live (11k) — TIL COMAINS dil SDI DINGIY Value Ulat IS USEU LO NTL UIE WEUIT OF d PaCKel. IN SOUICE UEVICE UI UIE IPV4 PACKEL SELS Wie ila 11
value. It is decreased by one each time the packet is processed by a router. If the TTL field decrements to zero, the router discards the packet and sends an
Internet Control Message Protocol (ICMP) Time Exceeded message to the source IP address. Because the router decrements the TTL of each packet, the router
must also recalculate the Header Checksum.
« Protocol - This field is used to identify the next level protocol. This 8-bit binary value indicates the data payload type that the packet is carrying, which enables
the network layer to pass the data to the appropriate upper-layer protocol. Common values include ICMP (1), TCP (6), and UDP (17).
« Header Checksum - This is used to detect corruption in the IPv4 header.
« Source IPv4 Address - This contains a 32-bit binary value that represents the source IPv4 address of the packet. The source IPv4 address is always a unicast
address.
« Destination IPv4 Address - This contains a 32-bit binary value that represents the destination IPv4 address of the packet. The destination IPv4 address is a
unicast, multicast, or broadcast address.
The two most commonly referenced fields are the source and destination IP addresses. These fields identify where the packet is coming
from and where it is going. Typically, these addresses do not change while travelling from the source to the destination.
The Internet Header Length (IHL), Total Length, and Header Checksum fields are used to identify and validate the packet.
Other fields are used to reorder a fragmented packet. Specifically, the IPv4 packet uses Identification, Flags, and Fragment Offset fields to
keep track of the fragments. A router may have to fragment an IPv4 packet when forwarding it from one medium to another with a smaller
MTU.
The Options and Padding fields are rarely used and are beyond the scope of this module.
‘ _ &
1 } ‘ s cy 1
> “
> , , © ve 7
( N .
aay -


## Bagian 33
<!-- 2026-12-13 14:30:51 -->

=< 8.2.3 Video - Sample IPv4 Headers in Wireshark CA SW |/@
8.2.3 Video - Sample IPv4 Headers in Wireshark
Click Play in the figure to view a demonstration of examining IPv4 headers in a Wireshark capture.
Video - Sample IPv4 Headers in Wireshark
This video will cover the following:
- IPv4 Ethernet packets in Wireshark
- The control information
- The difference between pac


## Bagian 34
<!-- 2026-12-13 14:32:46 -->

=< 8.2.4 Check Your Understanding - IPv4 Packet CA BN | @
| | > ~~ @ /
‘ - »
Ouestion 1
What are the two most commonly referenced fields in an IPv4 packet header that indicate where the packet is coming from and where it
is going? (Choose two.)
0 Source IP address
0 Differentiated Services (DS)
O sTime to Live
0 __sDestination IP address
0 Protocol
1 of 4 Questions
Skip All Skip Question Submit


## Bagian 35
<!-- 2026-12-13 14:33:03 -->

=< 8.2.4 Check Your Understanding - IPv4 Packet CA SW |/@
| ‘ ~~ - be a
; H | ? ~ = i _.”
< [a] B >
Question 2
Which statement is correct about IPv4 packet header fields?
O The Time to Live field is used to determine the priority of each packet.
O The source and destination IPv4 addresses remain the same while travelling from source to destination.
O The Version field identifies the next level protocol.
O The Total Length and Header Checksum fields are used to reorder a fragmented packet.
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 36
<!-- 2026-12-13 14:33:19 -->

=< 8.2.4 Check Your Understanding - IPv4 Packet CA BN @®
| | > ~~ e /
" -
< {ai} [a] & >
Question 3
Which field is used to detect corruption in the IPv4 header?
© Header Checksum
© _ TimetoLive
© _ Differentiated Services (DS)
© Protocol
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 37
<!-- 2026-12-13 14:33:30 -->

=< 8.2.4 Check Your Understanding - IPv4 Packet CA BN @®
| | > ~~ ° /
; - a
€ far} {a2} jas aa >
Question 4
Which field includes common values such as ICMP (1), TCP (6), and UDP (17)?
© Protocol
© Header Checksum
© _ TimetoLive
O Differentiated Services (DS)
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 38
<!-- 2026-12-13 14:33:43 -->

=< 8.2.4 Check Your Understanding - IPv4 Packet CA SW |/@
| OR Ii as a 3
55
< fa fe Tel [ce] EA >
You have scored 100%.
Congratulations, you have passed the exam.

