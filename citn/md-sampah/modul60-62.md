
## Bagian 1
<!-- 2026-12-03 20:20:08 -->

| 1 5 | Ta” - ~~
| | ‘ ae el .
| \* 4 . °
| , } 1 h s
lt | Pa ae "8, 2 wry $
Mu / 4 | ‘ q . ? 4 L '
6.0.1 Why should I take this module?
Welcome to Data Link Layer!
Every network has physical components and media connecting the components. Different types of media need different information
about the data in order to accept it and move it across the physical network. Think of it this way: A well-hit golf ball moves through the air
fast and far. It can also move through water but not as fast or as far unless it is helped by a more forceful hit. This is because the golf ball
is traveling through a different medium; water instead of air.
Data must have help to move it across different media. The data link layer provides this help. As you might have guessed, this help differs
based on a number of factors. This module gives you an overview of these factors, how they affect data, and the protocols designed to
ensure successful delivery. Let’s get started!
. | id ‘ 2, ~~
“ 7 7 F '
| FP a A’ .


## Bagian 2
<!-- 2026-12-03 20:20:15 -->

, | TM ~ Pa a

6.0.2 What will | learn to do in this module?

Module Title: Data Link Layer

Module Objective: Explain how media access control in the data link layer supports communication across networks.
Topic Title Topic Objective
Purpose of the Data Link Describe the purpose and function of the data link layer in preparing communication for
Layer transmission on specific media.
Topologies Compare the characteristics of media access control methods on WAN and LAN topologies.
Data Link Frame Describe the characteristics and functions of the data link frame.


## Bagian 3
<!-- 2026-12-03 20:20:22 -->

OP) BP PUM See i ee TI —

6.1.1 The Data Link Layer
The data link layer of the OSI model (Layer 2), as shown in the figure, prepares network data for the physical network. The data link layer
is responsible for network interface card (NIC) to network interface card communications. The data link layer does the following:

+ Enables upper layers to access the media. The upper layer protocol is completely unaware of the type of media that is used to

forward the data.

» Accepts data, usually Layer 3 packets (i.e., IPv4 or IPv6), and encapsulates them into Layer 2 frames.

+ Controls how data is placed and received on the media.

+ Exchanges frames between endpoints over the network media.

+ Receives encapsulated data, usually Layer 3 packets, and directs them to the proper upper-layer protocol.

+ Performs error detection and rejects any corrupt frame.


## Bagian 4
<!-- 2026-12-03 20:20:25 -->

| (—
» Data Link The data link layer prepares network
data for the physical network


## Bagian 5
<!-- 2026-12-03 20:20:29 -->

» Data Link The data link layer prepares network
data for the physical network
——-——————————
In computer networks, a node is a device that can receive, create, store, or forward data along a communications path. A node can be
either an end device such as a laptop or mobile phone, or an intermediary device such as an Ethernet switch.
Without the data link layer, network layer protocols such as IP would have to make provisions for connecting to every type of media that
could exist along a delivery path. Additionally, every time a new network technology or medium was developed IP, would have to adapt.
The figure displays an example of how the data link layer adds Layer 2 Ethernet destination and source NIC information to a Layer 3
packet. It would then convert this information to a format supported by the physical layer (i.e., Layer 1).
asi
Web Server
PC1 | 12 13 192.168.1.5
SSNS


## Bagian 6
<!-- 2026-12-03 20:20:34 -->

Without the data link layer, network layer protocols such as IP would have to make provisions for connecting to every type of media that
could exist along a delivery path. Additionally, every time a new network technology or medium was developed IP, would have to adapt.
The figure displays an example of how the data link layer adds Layer 2 Ethernet destination and source NIC information to a Layer 3
packet. It would then convert this information to a format supported by the physical layer (i.e., Layer 1).
asi
Web Server
PC1 | L2 13 192.168.1.5
—$
wen ~~
L2 = Layer 2 s inati
Pee ource IP Destination IP
L3 = Layer 3 Destination NIC Source NIC 192.168.1.110 192.168.1.5
wm ——
L2 Header L3 IP Packet


## Bagian 7
<!-- 2026-12-03 20:20:39 -->

6.1.2 IEEE 802 LAN/MAN Data Link Sublayers
IEEE 802 LAN/MAN standards are specific to Ethernet LANs, wireless LANs (WLAN), wireless personal area networks (WPAN) and other
types of local and metropolitan area networks. The IEEE 802 LAN/MAN data link layer consists of the following two sublayers:

+ Logical Link Control (LLC) - This IEEE 802.2 sublayer communicates between the networking software at the upper layers and the
device hardware at the lower layers. It places information in the frame that identifies which network layer protocol is being used for
the frame. This information allows multiple Layer 3 protocols, such as IPv4 and IPv6, to use the same network interface and media.

+ Media Access Control (MAC) - Implements this sublayer (IEEE 802.3, 802.11, or 802.15) in hardware. It is responsible for data
encapsulation and media access control. It provides data link layer addressing and it is integrated with various physical layer
technologies.

The figure shows the two sublayers (LLC and MAC) of the data link layer.
Network Network Layer Protocol
hlaye hlaver — 20


## Bagian 8
<!-- 2026-12-03 20:20:43 -->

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


## Bagian 9
<!-- 2026-12-03 20:20:50 -->

standards for Fast standards for standards for
Ethernet, Gigabit different types of Bluetooth, RFID,
Ethernet, etc. wireless etc.
communications
Physical
The LLC sublayer takes the network protocol data, which is typically an IPv4 or IPv6 packet, and adds Layer 2 control information to help
deliver the packet to the destination node.
The MAC sublayer controls the NIC and other hardware that is responsible for sending and receiving data on the wired or wireless
LAN/MAN medium.
The MAC sublayer provides data encapsulation:
+ Frame delimiting - The framing process provides important delimiters to identify fields within a frame. These delimiting bits provide
synchronization between the transmitting and receiving nodes.
« Addressing - Provides source and destination addressing for transporting the Layer 2 frame between devices on the same shared
medium.
- Error detection - Includes a trailer used to detect transmission errors.
The MAC sublayer also provides media access control, allowing multiple devices to communicate over a shared (half-duplex) medium.
Full-duplex communications do not require access control.


## Bagian 10
<!-- 2026-12-03 20:20:54 -->

6.1.3 Providing Access to Media
Each network environment that packets encounter as they travel from a local host to a remote host can have different characteristics. For
example, an Ethernet LAN usually consists of many hosts contending for access on the network medium. The MAC sublayer resolves this.
With serial links the access method may only consist of a direct connection between only two devices, usually two routers. Therefore,
they do not reguire the technigues employed by the IEEE 802 MAC sublayer.
Router interfaces encapsulate the packet into the appropriate frame. A suitable media access control method is used to access each link.
In any given exchange of network layer packets, there may be numerous data link layers and media transitions.
At each hop along the path, a router performs the following Layer 2 functions:

1. Accepts a frame from a medium

2. De-encapsulates the frame

3. Re-encapsulates the packet into a new frame

4. Forwards the new frame appropriate to the medium of that segment of the physical network
Press play to view the animation. The router in the figure has an Ethernet interface to connect to the LAN and a serial interface to connect
to the WAN. As the router processes frames, it will use data link layer services to receive the frame from one medium, de-encapsulate it
to the Layer 3 PDU, re-encapsulate the PDU into a new frame, and place the frame on the medium of the next link of the network.

Serial Connection


## Bagian 11
<!-- 2026-12-03 20:20:59 -->

4. Forwards the new frame appropriate to the medium of that segment of the physical network
Press play to view the animation. The router in the figure has an Ethernet interface to connect to the LAN and a serial interface to connect
to the WAN. As the router processes frames, it will use data link layer services to receive the frame from one medium, de-encapsulate it
to the Layer 3 PDU, re-encapsulate the PDU into a new frame, and place the frame on the medium of the next link of the network.
Serial Connection
Ethernet Connection

The data link layer is responsible for

controlling the transfer of frames across

the media.


## Bagian 12
<!-- 2026-12-03 20:21:19 -->

| | ui - - e a
Res , =.
6.1.4 Data Link Layer Standards
Data link layer protocols are generally not defined by Request for Comments (RFCs), unlike the protocols of the upper layers of the
TCP/IP suite. The Internet Engineering Task Force (IETF) maintains the functional protocols and services for the TCP/IP protocol suite in
the upper layers, but they do not define the functions and operation of the TCP/IP network access layer.
Engineering organizations that define open standards and protocols that apply to the network access layer (i.e., the OSI physical and data
link layers) include the following:
+ Institute of Electrical and Electronics Engineers (IEEE)
+ International Telecommunication Union (ITU)
+ International Organization for Standardization (ISO)
+ American National Standards Institute (ANSI)
The logos for these organizations are shown in the figure.
Engineering Organization Logos


## Bagian 13
<!-- 2026-12-03 20:21:23 -->

IEEE (ansi
CSS

TU) pe
LB E24


## Bagian 14
<!-- 2026-12-03 20:21:28 -->

. | T ad Pd « e
| ‘ it | , ary "8, 2 wre $
| /' | 1g bed ? 1 “ '
« @ >
Question 1
What is another name for the OSI data link layer?
O  Layer2
O Layer 6
O Layer 1
O  Layer3
1 of 6 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-03 20:21:35 -->

. | TA Pd “ e
¢ - 4
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
< Jar) Jaa) >

Question 2

The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.)
00 Media Access Control
GO Link Control Protocol
0 Logical Link Control
0 Network Control Protocol

2 of 6 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-03 20:21:45 -->

: | T ad Pd « e
¢ . 4
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
X Jail faz las >

Question 3

What is the responsibility of the MAC sublayer?
O Provides the method to get the frame on and off the media
O Communicates with the network layer (Layer 3)
O Adds Layer 3 addresses to the frame
O Transmits the bits on the media

3 of 6 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-12-03 20:22:01 -->

: | T ad Pd « e
\'s - #
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
X {ar} faz] Jas ey >
Question 4
What Layer 2 function does a router perform? (Choose three.)
0 Accepts a frame from a medium
0 Refers to its Layer 3 routing table for a matching destination network
0 De-encapsulates the frame
0 Re-encapsulates the packet into a new frame
4 of 6 Questions
Skip All Skip Question Submit


## Bagian 18
<!-- 2026-12-03 20:22:09 -->

| ‘ it | . ary "8, o wry “aa
(A 1g bd ? 1 . { |
€ far] {a2} jas ey >
Question 4
What Layer 2 function does a router perform? (Choose three.)
0 Accepts a frame from a medium
0 Refers to its Layer 3 routing table for a matching destination network
| De-encapsulates the frame |
| Re-encapsulates the packet into a new frame |
4 of 6 Questions
Skip All Skip Question Submit


## Bagian 19
<!-- 2026-12-03 20:22:17 -->

| 4 | T ad DD « e
¢ . 4
| | uu 4 4 3 “
| | ; -
| ‘ It i , atte "8, 2 wre $
X far} {a2} Jas} Jaa las >
Question 5
The media access control method used depends on which two criteria?
0 Media sharing
0 Type of data
0 Topology
0 Transport layer protocol
0 Layer 3 IP protocol
5 of 6 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-12-03 20:22:36 -->

: | | ad DD « e
| "MX : ete AE
| It | , at "8, 2 wry an
K Jarl faz} jas} jas os| (Be) >
Question 6
Which organization defines standards for the network access layer (i.e., the OSI physical and data link layers)?
©O IANA
O_ Cisco
O [ETF
© IEEE
6 of 6 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-12-03 20:22:48 -->

hg
€ [ar] {a2} (as) (aa) (as) (as) MERASA >
Question 2
The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.)
Media Access Control
Logical Link Control


## Bagian 22
<!-- 2026-12-03 20:22:52 -->

DIN Manan NN ee ee
€ [ar] {a2} {a3} (aa) (as) (ae) MERASA >
Question 3
What is the responsibility of the MAC sublayer?
Provides the method to get the frame on and off the media
Communicates with the network layer (Layer 3)
Adds Layer 3 addresses to the frame
| x Transmits the bits on the media N


## Bagian 23
<!-- 2026-12-03 20:22:54 -->

hg
€ [ar] {a2} (as) (aa) (as) (ae) MERK >

Question 4

What Layer 2 function does a router perform? (Choose three.)

| Y Accepts a frame from a medium |

Refers to its Layer 3 routing table for a matching destination network
| Y De-encapsulates the frame N
| Y Re-encapsulates the packet into a new frame N


## Bagian 24
<!-- 2026-12-03 20:22:57 -->

hg
€ [ar] {a2} (as) (aa) (as) (ae) MERK >
Question 5
The media access control method used depends on which two criteria?
Media sharing
Type of data
Layer 3 IP protocol


## Bagian 25
<!-- 2026-12-03 20:23:09 -->

| .. - - e PF
| it | . ary "8, o wry “aa
‘ > r
| / 4 | a d . e ' LI | 1
SN | »
Ouestion 2
The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.)
| Hj Media Access Control |
0 Logical Link Control
| Link Control Protocol
0 Network Control Protocol
2 of 6 Questions


## Bagian 26
<!-- 2026-12-03 20:23:30 -->

hg
€ [ar] {a2} (as) (aa) (as) (as) MERASA >
Question 2
The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.)
| Y Media Access Control |
Logical Link Control
| x Link Control Protocol N
Network Control Protocol


## Bagian 27
<!-- 2026-12-03 20:23:42 -->

| ‘ it | . ary "8, o wry “aa
| / 4 | a d . ? ' ° | 1
SN | »
Ouestion 2
The IEEE 802 LAN/MAN data link layer consists of which two sublayers? (Choose two.)
| Hj Media Access Control |
GO Link Control Protocol
| Logical Link Control |
0 Network Control Protocol
2 of 6 Questions


## Bagian 28
<!-- 2026-12-03 20:23:45 -->

| T ad Pd e
‘ it | , ary "8, 2 wre “aa
' fi | ‘ q . ? 4 7 1 \
< aj [ee] Ia >
Question 3
What is the responsibility of the MAC sublayer?
O Communicates with the network layer (Layer 3)
| O Adds Layer 3 addresses to the frame |
O Transmits the bits on the media
O Provides the method to get the frame on and off the media
3 of 6 Questions
Skip All Skip Question Submit


## Bagian 29
<!-- 2026-12-03 20:23:51 -->

| .. - - e PF
| ‘ it | . ary "8, o wry “aa
v/ 1g bed Fi * | |
< aj la @ >
Question 3
What is the responsibility of the MAC sublayer?
O Communicates with the network layer (Layer 3)
O Adds Layer 3 addresses to the frame
O Transmits the bits on the media
| © Provides the method to get the frame on and off the media |
3 of 6 Questions


## Bagian 30
<!-- 2026-12-03 20:23:59 -->

| ni - e PF
h im | 1 “ ,
| at it | , ary "8, o wry &
X far} {a2} Jas} Jaa las >
Question 5
The media access control method used depends on which two criteria?
| DO  Typeofdata |
| Topology |
0 Transport layer protocol
O Layer3IP protocol
0 Media sharing
5 of 6 Questions
Skip All Skip Question Submit


## Bagian 31
<!-- 2026-12-03 20:24:01 -->

| t ae * i
| ‘ It | : a : | "8, » “Su! i
< Ql 02| |as| | Q4 las >
Question 5
The media access control method used depends on which two criteria?
DO  Typeof data
| Topology |
0 Transport layer protocol
O Layer3IP protocol
0 Media sharing
5 of 6 Questions
Skip All Skip Question Submit


## Bagian 32
<!-- 2026-12-03 20:24:17 -->

4 AN - ° |
€ Jar} {a2} Jas} Jaal jas} | a6 | ResultPage | >
You have scored 83%.
Congratulations, you have passed the exam.


## Bagian 33
<!-- 2026-12-03 20:24:22 -->

6.2.1 Physical and Logical Topologies

As you learned in the previous topic, the data link layer prepares network data for the physical network. It must know the logical topology
Of a network in order to be able to determine what is needed to transfer frames from one device to another. This topic explains the ways
in which the data link layer works with different logical network topologies.

The topology of a network is the arrangement, or the relationship, of the network devices and the interconnections between them.

There are two types of topologies used when describing LAN and WAN networks:

+ Physical topology - Identifies the physical connections and how end devices and intermediary devices (i.e, routers, switches, and
wireless access points) are interconnected. The topology may also include specific device location such as room number and
location on the equipment rack. Physical topologies are usually point-to-point or star.

+ Logical topology - Refers to the way a network transfers frames from one node to the next. This topology identifies virtual
connections using device interfaces and Layer 3 IP addressing schemes.

The data link layer “sees” the logical topology of a network when controlling data access to the media. It is the logical topology that
influences the type of network framing and media access control used.
The figure displays a sample physical topology for a small sample network.
Physical Topology
C Internet | Rm: 2124
: 1” Rack 1 _. _- a.n


## Bagian 34
<!-- 2026-12-03 20:24:31 -->

Physical Topology
Ge Rm: 2124
| Rack 1
Class 1: Rm: 2125
Server Room: Rm: 2158 Shelf 1
Web Tana —
ac —
Shelf 1 SE S3 |
Rack 1 rs
Rack 1 Rack 1 : ”
Email Server SHEL Shelf 1 Shelf 2 Class 2: Rm: 2126
Rack 2 —— ~~
Shelf 2 NESI a a — |
s1 Ri | s4
i Rack 1
File S
wack Pes Rack 1 Class 3: Rm: 2127
Shelf 3 MEI == Shelf 3 |
s2 ———
S5
2
IT Office: Rm: 2159
The next figure displays a sample logical topology for the same network.


## Bagian 35
<!-- 2026-12-03 20:24:37 -->

The next figure displays a sample logical topology for the same network.
Logical Topology
Cm)
Network Network 192.168.100.0/24
192.168.10.0/24
G0/1 aa
Web Server s3
-
G0/0/1 Network T92.168.101.0)24
For G0/0/0
| Email Server = F0/2 =a GO/1) G0/2/0 al GO/1/0 =

S1 R1 0/1/1 G0/1 sa

FO/3 GO/2/1
Go/1 Network 192168702024
File Server 8 cor etwo " * "
=e) —-
GO/1
7 S5
uu w “mrwrwre—vrvr rr — —~
oe |
Network
192.168.11.0/24


## Bagian 36
<!-- 2026-12-03 20:24:41 -->

6.2.2 WAN Topologies
The figures illustrate how WANs are commonly interconnected using three common physical WAN topologies.
This is the simplest and most common WAN topology. It consists of a permanent link between two endpoints.
A hybrid is a variation or combination of any topologies. For example, a partial mesh is a hybrid topology in which some, but not all, end
devices are interconnected.


## Bagian 37
<!-- 2026-12-03 20:24:50 -->

Click each button for more information.
Point-to-Point Hub and Spoke Mesh
This isa WAN version of the star topology in which a central site interconnects branch sites through the use of point-to-point links.
Branch sites cannot exchange data with other branch sites without going through the central site.
A hybrid is a variation or combination of any topologies. For example, a partial mesh is a hybrid topology in which some, but not all, end


## Bagian 38
<!-- 2026-12-03 20:24:53 -->

Click each button for more information.
Tenan Ta pe wn |
This topology provides high availability but requires that every end system is interconnected to every other system. Therefore, the
administrative and physical costs can be significant. Each link is essentially a point-to-point link to the other node.
A hybrid is a variation or combination of any topologies. For example, a partial mesh is a hybrid topology in which some, but not all, end
devices are interconnected.


## Bagian 39
<!-- 2026-12-03 20:25:01 -->

6.2.3 Point-to-Point WAN Topology
Physical point-to-point topologies directly connect two nodes, as shown in the figure. In this arrangement, two nodes do not have to
share the media with other hosts. Additionally, when using a serial communications protocol such as Point-to-Point Protocol (PPP), a
node does not have to make any determination about whether an incoming frame is destined for it or another node. Therefore, the logical
data link protocols can be very simple, as all frames on the media can only travel to or from the two nodes. The node places the frames
on the media at one end and those frames are taken from the media by the node at the other end of the point-to-point circuit.
Node 1
" Node 2
Point-to-point topologies are limited to two nodes.
Note: A point-to-point connection over Ethernet requires the device to determine if the incoming frame is destined for this node.
A source and destination node may be indirectly connected to each other over some geographical distance using multiple intermediary
devices. However, the use of physical devices in the network does not affect the logical topology, as illustrated in the figure. In the figure,
addina intermediarv phvsical connections mav not chanae the loaical topoloav. The loaical point-to-point connection is the same.


## Bagian 40
<!-- 2026-12-03 20:25:10 -->

Node 1
» Node 2
Point-to-point topologies are limited to two nodes.
Note: A point-to-point connection over Ethernet reguires the device to determine if the incoming frame is destined for this node.
A source and destination node may be indirectly connected to each other over some geographical distance using multiple intermediary
devices. However, the use of physical devices in the network does not affect the logical topology, as illustrated in the figure. In the figure,
adding intermediary physical connections may not change the logical topology. The logical point-to-point connection is the same.
Source Destination
Node Node
ue Frame Frame ~~
ang Frame Frame —
w{-------- om ae mm Se. —------->


## Bagian 41
<!-- 2026-12-03 20:25:16 -->

6.2.4 LAN Topologies

In multiaccess LANs, end devices (i.e., nodes) are interconnected using star or extended star topologies, as shown in the figure. In this
type of topology, end devices are connected to a central intermediary device, in this case, an Ethernet switch. An extended star extends
this topology by interconnecting multiple Ethernet switches. The star and extended topologies are easy to install, very scalable (easy to
add and remove end devices), and easy to troubleshoot. Early star topologies interconnected end devices using Ethernet hubs.

At times there may be only two devices connected on the Ethernet LAN. An example is two interconnected routers. This would be an
example of Ethernet used on a point-to-point topology.

Legacy LAN Topologies

Early Ethernet and legacy Token Ring LAN technologies included two other types of topologies:

+ Bus - All end systems are chained to each other and terminated in some form on each end. Infrastructure devices such as switches
are not required to interconnect the end devices. Legacy Ethernet networks were often bus topologies using coax cables because it
was inexpensive and easy to set up.

+ Ring - End systems are connected to their respective neighbor forming a ring. The ring does not need to be terminated, unlike in
the bus topology. Legacy Fiber Distributed Data Interface (FDDI) and Token Ring networks used ring topologies.

The figures illustrate how end devices are interconnected on LANs. It is common for a straight line in networking graphics to represent an
Ethernet LAN including a simple star and an extended star.
Physical Topologies


## Bagian 42
<!-- 2026-12-03 20:25:46 -->

the bus topology. Legacy Fiber Distributed Data Interface (FDDI) and Token Ring networks used ring topologies.
The figures illustrate how end devices are interconnected on LANs. It is common for a straight line in networking graphics to represent an
Ethernet LAN including a simple star and an extended star.
Physical Topologies
Star Topology Extended Star Topology


## Bagian 43
<!-- 2026-12-03 20:25:50 -->

Physical Topologies
Star Topology Extended Star Topology
Bus Topology Ring Topology


## Bagian 44
<!-- 2026-12-03 20:26:05 -->

6.2.5 Half and Full Duplex Communication
Understanding duplex communication is important when discussing LAN topologies because it refers to the direction of data transmission
between two devices. There are two common modes of duplex.
Half-duplex communication
Both devices can transmit and receive on the media but cannot do so simultaneously. WLANs and legacy bus topologies with Ethernet
hubs use the half-duplex mode. Half-duplex allows only one device to send or receive at a time on the shared medium. Click play in the
figure to see the animation showing half-duplex communication.
Hub
Server


## Bagian 45
<!-- 2026-12-03 20:26:25 -->

between two devices. There are two common modes of duplex.
Half-duplex communication
Both devices can transmit and receive on the media but cannot do so simultaneously. WLANs and legacy bus topologies with Ethernet
hubs use the half-duplex mode. Half-duplex allows only one device to send or receive at a time on the shared medium. Click play in the
figure to see the animation showing half-duplex communication.
Hub

Server

Full-duplex communication


## Bagian 46
<!-- 2026-12-03 20:26:30 -->

Full-duplex communication
Both devices can simultaneously transmit and receive on the shared media. The data link layer assumes that the media is available for
transmission for both nodes at any time. Ethernet switches operate in full-duplex mode by default, but they can operate in half-duplex if
connecting to a device such as an Ethernet hub. Click play in the figure to see the animation showing full-duplex communication.
= Switch
Server
In summary, half-duplex communications restrict the exchange of data to one direction at a time. Full-duplex allows the sending and


## Bagian 47
<!-- 2026-12-03 20:26:38 -->

In summary, half-duplex communications restrict the exchange of data to one direction at a time. Full-duplex allows the sending and
receiving of data to happen simultaneously.
Itis important that two interconnected interfaces, such as a host NIC and an interface on an Ethernet switch, operate using the same
duplex mode. Otherwise, there will be a duplex mismatch creating inefficiency and latency on the link.
a O we — t - 1: t ¥ 3.
LX. e oS ; a
" ". “ P 1
1. Yes ye ; ce i J
| Na aa - . . r
Mi 1 Tg . N s ,
Li “tg 1 - “ , : Li p —. 1
WN . ty voy |
| ' ', SN :
| | \ bi >
' ay > 4 aS
ij 1 ! - ~~ ~ « Ii» ‘ a a. a ;
: . ~ 2 » .
au | im Sa a | a |


## Bagian 48
<!-- 2026-12-03 20:26:49 -->

CU UE. 6a ee meh BO OO. 3. Sh cok ”—— ‘(OOOO

6.2.6 Access Control Methods
Ethernet LANs and WLANs are examples of multiaccess networks. A multiaccess network is a network that can have two or more end
devices attempting to access the network simultaneously.
Some multiaccess networks require rules to govern how devices share the physical media. There are two basic access control methods
for shared media:

+ Contention-based access

+ Controlled access
Contention-based access
In contention-based multiaccess networks, all nodes are operating in half-duplex, competing for the use of the medium. However, only
one device can send at a time. Therefore, there is a process if more than one device transmits at the same time. Examples of contention-
based access methods include the following:

+ Carrier sense multiple access with collision detection (CSMA/CD) used on legacy bus-topology Ethernet LANs

+ Carrier sense multiple access with collision avoidance (CSMA/CA) used on Wireless LANs

2“ .
Ethernet ful


## Bagian 49
<!-- 2026-12-03 20:27:10 -->

one device can send at a time. Therefore, there is a process if more than one device transmits at the same time. Examples of contention-
based access methods include the following:
+ Carrier sense multiple access with collision detection (CSMA/CD) used on legacy bus-topology Ethernet LANs
+ Carrier sense multiple access with collision avoidance (CSMA/CA) used on Wireless LANs
a 2
Ethernet Hub name
Shared Media
@
Controlled access
In a controlled-based multiaccess network, each node has its own time to use the medium. These deterministic types of legacy networks
are inefficient because a device must wait its turn to access the medium. Examples of multiaccess networks that use controlled access
include the following:


## Bagian 50
<!-- 2026-12-03 20:27:16 -->

Shared Media
@
Controlled access
In a controlled-based multiaccess network, each node has its own time to use the medium. These deterministic types of legacy networks
are inefficient because a device must wait its turn to access the medium. Examples of multiaccess networks that use controlled access
include the following:
+ Legacy Token Ring
« Legacy ARCNET
ou


## Bagian 51
<!-- 2026-12-03 20:27:29 -->

Token Ring Network
1) ”
“
Each node must wait for its turn to access the network medium.
Note: Today, Ethernet networks operate in full-duplex and do not reguire an access method.
> ~ = | i =


## Bagian 52
<!-- 2026-12-03 20:27:32 -->

6.2.7 Contention-Based Access - CSMA/CD
Examples of contention-based access networks include the following:
+ Wireless LAN (uses CSMA/CA)
+ Legacy bus-topology Ethernet LAN (uses CSMA/CD)
+ Legacy Ethernet LAN using a hub (uses CSMA/CD)
These networks operate in half-duplex mode, meaning only one device can send or receive at a time. This requires a process to govern
when a device can send and what happens when multiple devices send at the same time.
If two devices transmit at the same time, a collision will occur. For legacy Ethernet LANs, both devices will detect the collision on the
network. This is the collision detection (CD) portion of CSMA/CD. The NIC compares data transmitted with data received, or by
recognizing that the signal amplitude is higher than normal on the media. The data sent by both devices will be corrupted and will need to
be resent.
Click each button for an image and description of the CSMA/CD process in legacy Ethernet LANs that use a hub.
PC1 Sends a Frame The Hub Receives the Frame The Hub Sends the Frame
PC1 has an Ethernet frame to send to PC3. The PC1 NIC needs to determine if any device is transmitting on the medium. If it does
not detect a carrier signal (in other words, it is not receiving transmissions from another device), it will assume the network is
available to send.
The PC1 NIC sends the Ethernet Frame when the medium is available, as shown in the figure.


## Bagian 53
<!-- 2026-12-03 20:28:03 -->

Click each button for an image and description of the CSMA/CD process in legacy Ethernet LANs that use a hub.
PC1 Sends a Frame The Hub Receives the Frame The Hub Sends the Frame
PC1 has an Ethernet frame to send to PC3. The PC1 NIC needs to determine if any device is transmitting on the medium. If it does
not detect a carrier signal (in other words, it is not receiving transmissions from another device), it will assume the network is
available to send.
The PC1 NIC sends the Ethernet Frame when the medium is available, as shown in the figure.

The medium is available so | will

send the Ethernet frame to PC3.

ay ee ii pc2
. a
PC3
td


## Bagian 54
<!-- 2026-12-03 20:28:08 -->

Click each button for an image and description of the CSMA/CD process in legacy Ethernet LANs that use a hub.
PC1 Sends a Frame The Hub Receives the Frame The Hub Sends the Frame
The Ethernet hub receives and sends the frame. An Ethernet hub is also Known as a multiport repeater. Any bits received on an
incoming port are regenerated and sent out all other ports, as shown in the figure.
If another device, such as PC2, wants to transmit, but is currently receiving a frame, it must wait until the channel is clear, as shown
in the figure.
I have a frame to send
but I have to wait because | am
receiving a frame.
r) »
| Frame |
PC3
=


## Bagian 55
<!-- 2026-12-03 20:28:15 -->

Click each button for an image and description of the CSMA/CD process in legacy Ethernet LANs that use a hub.
PC1 Sends a Frame The Hub Receives the Frame The Hub Sends the Frame
All devices attached to the hub will receive the frame. However, because the frame has a destination data link address for PC3, only
that device will accept and copy in the entire frame. All other device NICs will ignore the frame, as shown in the figure.
This frame is not for me, so | will
ignore it.
Ka Tm — Pca
. 2.
This frame is for me, so | will copy the} PC3
entire frame. Ta
a


## Bagian 56
<!-- 2026-12-03 20:28:31 -->

Click each button for an image and description of the CSMA/CD process in legacy Ethernet LANs that use a hub.
PC1 Sends a Frame The Hub Receives the Frame The Hub Sends the Frame
The Ethernet hub receives and sends the frame. An Ethernet hub is also Known as a multiport repeater. Any bits received on an
incoming port are regenerated and sent out all other ports, as shown in the figure.
If another device, such as PC2, wants to transmit, but is currently receiving a frame, it must wait until the channel is clear, as shown
in the figure.
| have a frame to send
but I have to wait because | am
receiving a frame.
» »
| Frame |
PC3
=


## Bagian 57
<!-- 2026-12-03 20:28:35 -->

6.2.8 Contention-Based Access - CSMA/CA
Another form of CSMA used by IEEE 802.11 WLANs is carrier sense multiple access/collision avoidance (CSMA/CA).
CMSA/CA uses a method similar to CSMA/CD to detect if the media is clear. CMSA/CA uses additional techniques. In wireless
environments it may not be possible for a device to detect a collision. CMSA/CA does not detect collisions but attempts to avoid them by
waiting before transmitting. Each device that transmits includes the time duration that it needs for the transmission. All other wireless
devices receive this information and know how long the medium will be unavailable.
In the figure, if host A is receiving a wireless frame from the access point, hosts B, and C will also see the frame and how long the
medium will be unavailable.
I see in the wireless frame that the channel is
unavailable for a specific amount of
time so | cannot send.
\
| see in the wireless frame
that the channel is going to be
unavailable for a specific
amount of time so | cannot send.
I'm receiving this wireless frame. 3
/


## Bagian 58
<!-- 2026-12-03 20:28:55 -->

I see in the wireless frame that the channel is
unavailable for a specific amount of
time so | cannot send.
N | see in the wireless frame
that the channel is going to be
unavailable for a specific
amount of time so | cannot send.
I'm receiving this wireless frame. aa
/
After a wireless device sends an 802.11 frame, the receiver returns an acknowledgment so that the sender knows the frame arrived.
Whether it is an Ethernet LAN using hubs, or a WLAN, contention-based systems do not scale well under heavy media use.


## Bagian 59
<!-- 2026-12-03 20:29:12 -->

/
After a wireless device sends an 802.11 frame, the receiver returns an acknowledgment so that the sender knows the frame arrived.
Whether it is an Ethernet LAN using hubs, or a WLAN, contention-based systems do not scale well under heavy media use.
Note: Ethernet LANs using switches do not use a contention-based system because the switch and the host NIC operate in full-duplex
mode.
oo - = — -
Ler: TS Ss ya
| ~ bad ¥ PO 3 4 “
CL YA N » » . f '
» } - 4 TA 9 a , '
1 » + > 9 P ‘
P3 " , & da —- “4 ;
> » ' ! : :
zz 2 | f


## Bagian 60
<!-- 2026-12-03 20:29:21 -->

h fk | 21 5
| Ik } io » J
' t | : ‘ “
a Naa fi ja " Hi >>». | . P JAN
6.2.9 Check Your Understanding - Topologies
@ Instructions:

« The exam consists of 5 questions and 70% is required to pass.
» You have unlimited attempts to pass the exam.
» You have no time limit per attempt to pass the exam.


## Bagian 61
<!-- 2026-12-03 20:29:26 -->

| | T ad Pd « e
¢ 4
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
< Ia >
Question 1
Which topology displays networking device layer IP addresses?
O Logical topology
DIP address topology
© Physical topology
O Aerial topology
1 of 5 Questions
Skip All Skip Question Submit


## Bagian 62
<!-- 2026-12-03 20:29:35 -->

: | T ad Pd « e
| “SINI : eT A
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
< [ar] @ >
Question 2
What kind of network would use point-to-point, hub and spoke, or mesh topologies?
O PAN
O uan
OQ WAN
OQ WLAN
2 of 5 Questions
Skip All Skip Question Submit


## Bagian 63
<!-- 2026-12-03 20:29:41 -->

. | T ad Pd « e
| It | , | H | "8, » wre
- Yi | 1 q e ? » 4 P
NN | >
Question 3
Which LAN topology is a hybrid topology?
© _ Extended star
O Ring
© Bus
© Star
3 of 5 Questions
Skip All Skip Question Submit


## Bagian 64
<!-- 2026-12-03 20:29:55 -->

. | T ad Pd « e
¢ . 4
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
«X Jar} {a2} jas aa >
Question 4
Which duplex communication method is used in WLANs?
O Simplex
©  Full-duplex
O  Haff-duplex
4 of 5 Questions
Skip All Skip Question Submit


## Bagian 65
<!-- 2026-12-03 20:30:04 -->

: | T ad Pd e 1
| ( ae” — o
Ls 4 -
it | , ac? "3 2 wre “aa
« t > »
' fi | ‘ q . ? 4 7 1 \
X far} {a2} Jas} Jaa 38 >
Question 5
Which media access control method is used in legacy Ethernet LANs?
O Carrier sense multiple access/collision detection
O Carrier sense multiple access/collision avoidance
O Carrier sense multiple access/collision destruction
O Carrier sense multiple access/collision annoyance
5 of 5 Questions
Skip All Skip Question Submit


## Bagian 66
<!-- 2026-12-03 20:30:23 -->

DN MEN NA ee en 0 yo
€ Jar} {a2} Jas} {aa} jas | ResuitPage >
Question 5
Which media access control method is used in legacy Ethernet LANs?
| Y Carrier sense multiple access/collision detection N
Carrier sense multiple access/collision avoidance
Carrier sense multiple access/collision destruction
Carrier sense multiple access/collision annoyance


## Bagian 67
<!-- 2026-12-03 20:30:26 -->

OW) BD Eee ee ee ||
« Jar} {a2} fas} jaa! jas | ResuitPage >
Question 4
Which duplex communication method is used in WLANs?
Simplex
| x Full-duplex N
Half-duplex


## Bagian 68
<!-- 2026-12-03 20:30:33 -->

DN MEN NA ee en 0 yo
X Jar {a2} Jas} {aa} jas >
Question 1
Which topology displays networking device layer IP addresses?
| Y Logical topology N
IP address topology
Physical topology
Aerial topology


## Bagian 69
<!-- 2026-12-03 20:30:47 -->

«aa B »

Question 3
Which LAN topology is a hybrid topology?

© _ Extended star

© Bus
| @ Ring |

© Star

3 of 5 Questions
Skip All Skip Question Submit


## Bagian 70
<!-- 2026-12-03 20:31:12 -->

DN MEN NA ee en 0 yo
€ Jar} jaz) jas} Jaal jas >
Question 2
What kind of network would use point-to-point, hub and spoke, or mesh topologies?
WLAN
| x PAN N
WAN
LAN


## Bagian 71
<!-- 2026-12-03 20:31:26 -->

. | T ad Pd « e
| It | , | H | "8, » wre
- Yi | 1 q e ? » 4 P
NN | >
Question 3
Which LAN topology is a hybrid topology?
O Ring
O star
© Bus
© _ Extended star
3 of 5 Questions
Skip All Skip Question Submit


## Bagian 72
<!-- 2026-12-03 20:31:29 -->

| -. Pd - e PF
| It | : ary "8, 2 ws “aa
< [ai] [a] B >
Question 2
What kind of network would use point-to-point, hub and spoke, or mesh topologies?
© WAN
| @ WLAN N
O uan
O Pan
2 of 5 Questions


## Bagian 73
<!-- 2026-12-03 20:32:34 -->

OW) BD Eee ee ee ||
€ Jarl {a2} as} faa! jas >
Question 2
What kind of network would use point-to-point, hub and spoke, or mesh topologies?
WAN
WLAN
oe
PAN


## Bagian 74
<!-- 2026-12-03 20:32:50 -->

: | T ad Pd « e
| “SINI : eT A
| ‘ it | , ary "8, 2 wre $
fi ‘ee e 20,1 |
< [ar] @ >
Question 2
What kind of network would use point-to-point, hub and spoke, or mesh topologies?
O PAN
OQ WAN
O uan
OQ WLAN
2 of 5 Questions
Skip All Skip Question Submit


## Bagian 75
<!-- 2026-12-03 20:33:02 -->

4 AN an ° “Gg
i 1 | | “ te - ” P J 4 —_
< [ai] [ca] (aa) (ee) (es) EA >
You have scored 80%.
Congratulations, you have passed the exam.

