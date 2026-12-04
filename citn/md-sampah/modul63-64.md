
## Bagian 1
<!-- 2026-12-03 20:41:50 -->

6.3.1 The Frame
This topic discusses in detail what happens to the data link frame as it moves through a network. The information appended to a frame is
determined by the protocol being used.
The data link layer prepares the encapsulated data (usually an IPv4 or IPv6 packet) for transport across the local media by encapsulating
it with a header and a trailer to create a frame.
The data link protocol is responsible for NIC-to-NIC communications within the same network. Although there are many different data link
layer protocols that describe data link layer frames, each frame type has three basic parts:

+ Header

» Data

+ Trailer
Unlike other encapsulation protocols, the data link layer appends information in the form of a trailer at the end of the frame.
All data link layer protocols encapsulate the data within the data field of the frame. However, the structure of the frame and the fields
contained in the header and trailer vary according to the protocol.
There is no one frame structure that meets the needs of all data transportation across all types of media. Depending on the environment,
the amount of control information needed in the frame varies to match the access control reguirements of the media and logical topology.
For example, a WLAN frame must include procedures for collision avoidance and therefore reguires additional control information when
compared to an Ethernet frame.
As shown in the figure, in a fragile environment, more controls are needed to ensure delivery. The header and trailer fields are larger as
more control information is needed.


## Bagian 2
<!-- 2026-12-03 20:42:07 -->

Unlike other encapsulation protocols, the data link layer appends information in the form of a trailer at the end of the frame.
All data link layer protocols encapsulate the data within the data field of the frame. However, the structure of the frame and the fields
contained in the header and trailer vary according to the protocol.
There is no one frame structure that meets the needs of all data transportation across all types of media. Depending on the environment,
the amount of control information needed in the frame varies to match the access control reguirements of the media and logical topology.
For example, a WLAN frame must include procedures for collision avoidance and therefore reguires additional control information when
compared to an Ethernet frame.
As shown in the figure, in a fragile environment, more controls are needed to ensure delivery. The header and trailer fields are larger as
more control information is needed.

ok”

Greater effort is needed to ensure delivery. This means higher overhead and slower transmission rates.


## Bagian 3
<!-- 2026-12-03 20:42:12 -->

6.3.2 Frame Fields
Framing breaks the stream into decipherable groupings, with control information inserted in the header and trailer as values in different
fields. This format gives the physical signals a structure that are by recognized by nodes and decoded into packets at the destination.
The generic frame fields are shown in the figure. Not all protocols include all these fields. The standards for a specific data link protocol
define the actual frame format.
Packet .
Header Trailer
(Data)
Frame : :
Addressing Type Error Detection Frame Stop
Start
Frame fields include the following:
- Frame start and stop indicator flags - Used to identify the beginning and end limits of the frame.
. Addressing - Indicates the source and destination nodes on the media.
+ Type - identifies the Layer 3 protocol in the data field.


## Bagian 4
<!-- 2026-12-03 20:42:21 -->

Packet .
Header Trailer
(Data)
Frame : :
Addressing Type Error Detection Frame Stop
Start
Frame fields include the following:

- Frame start and stop indicator flags - Used to identify the beginning and end limits of the frame.

. Addressing - Indicates the source and destination nodes on the media.

- Type - Identifies the Layer 3 protocol in the data field.

+ Control - Identifies special flow control services such as quality of service (QoS). QoS gives forwarding priority to certain types of messages. For example,

voice over IP (VoIP) frames normally receive priority because they are sensitive to delay.

+ Data - Contains the frame payload (i.e., packet header, segment header, and the data).

- Error Detection - Included after the data to form the trailer.
Data link layer protocols add a trailer to the end of each frame. In a process called error detection, the trailer determines if the frame
arrived without error. It places a logical or mathematical summary of the bits that comprise the frame in the trailer. The data link layer
adds error detection because the signals on the media could be subject to interference, distortion, or loss that would substantially
change the bit values that those signals represent.
A transmitting node creates a logical summary of the contents of the frame, known as the cyclic redundancy check (CRC) value. This
value is placed in the frame check sequence (FCS) field to represent the contents of the frame. In the Ethernet trailer, the FCS provides a
method for the receiving node to determine whether the frame experienced transmission errors.


## Bagian 5
<!-- 2026-12-03 20:42:32 -->

EECA IN II. A © ee MTA 8 " OTE “av uv“ 5

6.3.3 Layer 2 Addresses
The data link layer provides the addressing used in transporting a frame across a shared local media. Device addresses at this layer are
referred to as physical addresses. Data link layer addressing is contained within the frame header and specifies the frame destination
node on the local network. It is typically at the beginning of the frame, so the NIC can guickly determine if it matches its own Layer 2
address before accepting the rest of the frame. The frame header may also contain the source address of the frame.
Unlike Layer 3 logical addresses, which are hierarchical, physical addresses do not indicate on what network the device is located.
Rather, the physical address is unigue to the specific device. A device will still function with the same Layer 2 physical address even if the
device moves to another network or subnet. Therefore, Layer 2 addresses are only used to connect devices within the same shared
media, on the same IP network.
The figures illustrate the function of the Layer 2 and Layer 3 addresses. As the IP packet travels from host-to-router, router-to-router, and
finally router-to-host, at each point along the way the IP packet is encapsulated in a new data link frame. Each data link frame contains
the source data link address of the NIC sending the frame, and the destination data link address of the NIC receiving the frame.

Click each button for more information.

Host-to-Router Router-to-Router Router-to-Host

The source host encapsulates the Layer 3 IP packet in a Layer 2 frame. In the frame header, the host adds its Layer 2 address as the

source and the Layer 2 address for R1 as the destination.


## Bagian 6
<!-- 2026-12-03 20:42:59 -->

finally router-to-host, at each point along the way the IP packet is encapsulated in a new data link frame. Each data link frame contains
the source data link address of the NIC sending the frame, and the destination data link address of the NIC receiving the frame.
Click each button for more information.
Host-to-Router Router-to-Router Router-to-Host
The source host encapsulates the Layer 3 IP packet in a Layer 2 frame. In the frame header, the host adds its Layer 2 address as the
source and the Layer 2 address for R1 as the destination.
Original Source Final Destination
ha oe aa ai
-Ia— ea -sa—
192.168.1.110 Web Server
N 172.16.1.99
Destination NIC Source NIC Source IP Destination IP
L2 = Layer 2 L2 Header L3 IP Packet
L3 = Layer 3


## Bagian 7
<!-- 2026-12-03 20:43:09 -->

Click each button for more information.
Host-to-Router Router-to-Router Router-to-Host
R1 encapsulates the Layer 3 IP packet in a new Layer 2 frame. In the frame header, R1 adds its Layer 2 address as the source and
the Layer 2 address for R2 as the destination.
Original Source Final Destination
he ose ee ai
12 L2
« —ii— —sa— -fll—
192.168.1.110 Web Server
172.16.1.99
Destination NIC Source NIC Source IP Destination IP
[|
L2 = Layer 2 L2 Header L3 IP Packet
L3 = Layer 3
The data link layer address is only used for local delivery. Addresses at this layer have no meaning beyond the local network. Compare
this to Layer 3, where addresses in the packet header are carried from the source host to the destination host, regardless of the number
of network hops along the route.


## Bagian 8
<!-- 2026-12-03 20:43:15 -->

Click each button for more information.
Host-to-Router Router-to-Router Router-to-Host
R2 encapsulates the Layer 3 IP packet in a new Layer 2 frame. In the frame header, R2 adds its Layer 2 address as the source and
the Layer 2 address for the server as the destination.
Original Source Final Destination
ha oe aa aa
L2 L2
« —ii— —sa— -aa—
192.168.1.110 Web Server
172.16.1.99
Destination NIC Source NIC Source IP Destination IP
L2 = Layer 2 L2 Header L3 IP Packet
L3 = Layer 3
The data link layer address is only used for local delivery. Addresses at this layer have no meaning beyond the local network. Compare
this to Layer 3, where addresses in the packet header are carried from the source host to the destination host, regardless of the number
of network hops along the route.


## Bagian 9
<!-- 2026-12-03 20:43:22 -->

192.168.1.110 172.16.1.99
L2 = Layer 2 L2 Header L3 IP Packet
L3 = Layer 3
The data link layer address is only used for local delivery. Addresses at this layer have no meaning beyond the local network. Compare
this to Layer 3, where addresses in the packet header are carried from the source host to the destination host, regardless of the number
of network hops along the route.
If the data must pass onto another network segment, an intermediary device, such as a router, is necessary. The router must accept the
frame based on the physical address and de-encapsulate the frame in order to examine the hierarchical address, which is the IP address.
Using the IP address, the router can determine the network location of the destination device and the best path to reach it. When it knows
where to forward the packet, the router then creates a new frame for the packet, and the new frame is sent on to the next network
segment toward its final destination.
: f i - Le . 4
| | (Ng aa, a
j ; ba ¥ dj * “a = en, .
1/ ‘ me ah Tn , api ,
» i 2 ¢
IC UT 1 2 2 t5 Na ae - a |
. ‘ - -
’ | 4 , , ', > 4
(+ 1 , ‘ © ~é tr ——— PM ; f
> - 2


## Bagian 10
<!-- 2026-12-03 20:43:37 -->

6.3.4 LAN and WAN Frames
Ethernet protocols are used by wired LANs. Wireless communications fall under WLAN (IEEE 802.11) protocols. These protocols were
designed for multiaccess networks.
WANs traditionally used other types of protocols for various types of point-to-point, hub-spoke, and full-mesh topologies. Some of the
common WAN protocols over the years have included:

+ Point-to-Point Protocol (PPP)

+ High-Level Data Link Control (HDLC)

« Frame Relay

+ Asynchronous Transfer Mode (ATM)

« X.25
These Layer 2 protocols are now being replaced in the WAN by Ethernet.
In a TCP/IP network, all OSI Layer 2 protocols work with IP at OSI Layer 3. However, the Layer 2 protocol used depends on the logical
topology and the physical media.
Each protocol performs media access control for specified Layer 2 logical topologies. This means that a number of different network
devices can act as nodes that operate at the data link layer when implementing these protocols. These devices include the NICs on
computers as well as the interfaces on routers and Layer 2 switches.
The Layer 2 protocol that is used for a particular network topology is determined by the technology used to implement that topology. The
technology used is determined by the size of the network, in terms of the number of hosts and the geographic scope, and the services to
be provided over the network.
A LAN typically uses a high bandwidth technology capable of supporting large numbers of hosts. The relatively small geographic area of
a LAN (a single building or a multi-building campus) and its high density of users make this technology cost-effective.
However, using a high bandwidth technology is usually not cost-effective for WANs that cover large geographic areas (cities or multiple
cities, for example). The cost of the long-distance physical links and the technology used to carry the signals over those distances
tunicallu results in lower handwidth canacitv


## Bagian 11
<!-- 2026-12-03 20:44:05 -->

So rani noiay
+ Asynchronous Transfer Mode (ATM)
« X.25
These Layer 2 protocols are now being replaced in the WAN by Ethernet.
In a TCP/IP network, all OSI Layer 2 protocols work with IP at OSI Layer 3. However, the Layer 2 protocol used depends on the logical
topology and the physical media.
Each protocol performs media access control for specified Layer 2 logical topologies. This means that a number of different network
devices can act as nodes that operate at the data link layer when implementing these protocols. These devices include the NICs on
computers as well as the interfaces on routers and Layer 2 switches.
The Layer 2 protocol that is used for a particular network topology is determined by the technology used to implement that topology. The
technology used is determined by the size of the network, in terms of the number of hosts and the geographic scope, and the services to
be provided over the network.
A LAN typically uses a high bandwidth technology capable of supporting large numbers of hosts. The relatively small geographic area of
a LAN (a single building or a multi-building campus) and its high density of users make this technology cost-effective.
However, using a high bandwidth technology is usually not cost-effective for WANs that cover large geographic areas (cities or multiple
cities, for example). The cost of the long-distance physical links and the technology used to carry the signals over those distances
typically results in lower bandwidth capacity.
The difference in bandwidth normally results in the use of different protocols for LANs and WANs.
Data link layer protocols include:
+ Ethernet
+ 802.11 Wireless
+ Point-to-Point Protocol (PPP)
+ High-Level Data Link Control (HDLC)
« Frame Relay
Click Play to see an animation of examples of Layer 2 protocols.


## Bagian 12
<!-- 2026-12-03 20:44:16 -->

TA
SS Pa"
CD
S,
Co
CD
Co
S2 PP
@
Cc)

Pa -
PPP Frame 3
f


## Bagian 13
<!-- 2026-12-03 20:44:30 -->

TPT
Pt."
Ethernet Frame


## Bagian 14
<!-- 2026-12-03 20:44:36 -->

¢ - 4
| | } 1 | | | r
1 | » : 5
« @ >
Question 1
What does the data link layer add to a Layer 3 packet to create a frame? (Choose two.)
OO Header
O Trailer
0 Flags
(0 Seauence number
1 of 4 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-03 20:44:44 -->

¢ - 4
1 . | | | 1 4 »
} It | . ary "8, o wry “aa
» if j | Pr | e ? : 4 fe
SN >
Question 2
What is the function of the last field in a data link layer frame?
O To determine whether the frame experienced transmission errors
O To identify the Layer 3 protocol in the data field
O To identify the beginning and end limits of the frame
O To identify special flow control services such as quality of service (QoS)
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-03 20:45:00 -->

| | 7 Ii it~ . F
| ‘ It | . ary "8, o wry “aa
v/ 1g bd Fi * ; \
SN >
Question 2
What is the function of the last field in a data link layer frame?
| © To determine whether the frame experienced transmission errors
O To identify the Layer 3 protocol in the data field
O To identify the beginning and end limits of the frame
O To identify special flow control services such as quality of service (QoS)
2 of 4 Questions


## Bagian 17
<!-- 2026-12-03 20:45:02 -->

¢ - 4
1 a | | 1 4 hd
| It | . ary "8, o wry “aa
» if j | Pr | e ? : 4 fe
< aj [ee] Ia >
Question 3
Which lists the Layer 2 and Layer 3 address fields in the correct order?
O Destination NIC address, source NIC address, source IP address, destination IP address
O Source NIC address, destination NIC address, destination IP address, source IP address
O Destination NIC address, source NIC address, destination IP address, source IP address
O Source NIC address, destination NIC address, source IP address, destination IP address
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 18
<!-- 2026-12-03 20:45:13 -->

| | 4 ae Putt -
| | ‘ It : a H "8, » “Sa! i
X {ar} faz] Jas ey >
Question 4
Which of the following are data link layer protocols? (Choose three)
OD 802.11
oO pe
DO ppp
O Etnernet
DO upp
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 19
<!-- 2026-12-03 20:45:19 -->

| | / pa # P -
RL } A | .
| ‘ It | , ary "8, 2 wre —
€ far] {a2} jas ey >
Question 4
Which of the following are data link layer protocols? (Choose three)
| 802.11
oO »
DO ppp
O Etnernet
DO upp
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-12-03 20:45:21 -->

| | Ti it~ . F
| | , ae" od -
| at tt | , ary "8, o wry &
€ far] {a2} jas ey >
Question 4
Which of the following are data link layer protocols? (Choose three)
| 802.11
DO ppp
O Etnernet
DO upp
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-12-03 20:45:32 -->

4 AN - ° La
< {ar} fee) [2s] (cu) MEA >
You have scored 100%.
Congratulations, you have passed the exam.


## Bagian 22
<!-- 2026-12-03 20:45:38 -->

6.4.1 What did I learn in this module?

Purpose of the Data Link Layer

The data link layer of the OSI model (Layer 2) prepares network data for the physical network. The data link layer is responsible for
network interface card (NIC) to network interface card communications. Without the data link layer, network layer protocols such as IP,
would have to make provisions for connecting to every type of media that could exist along a delivery path. The IEEE 802 LAN/MAN data
link layer consists of the following two sublayers: LLC and MAC. The MAC sublayer provides data encapsulation through frame delimiting,
addressing, and error detection. Router interfaces encapsulate the packet into the appropriate frame. A suitable media access control
method is used to access each link. Engineering organizations that define open standards and protocols that apply to the network access
layer include: IEEE, ITU, ISO, and ANSI.

Topologies

The two types of topologies used in LAN and WAN networks are physical and logical. The data link layer “sees" the logical topology of a
network when controlling data access to the media. The logical topology influences the type of network framing and media access
control used. Three common types of physical WAN topologies are: point-to-point, hub and spoke, and mesh. Physical point-to-point
topologies directly connect two end devices (nodes). Adding intermediate physical connections may not change the logical topology. In
multi-access LANs, nodes are interconnected using star or extended star topologies. In this type of topology, nodes are connected to a
central intermediary device. Physical LAN topologies include: star, extended star, bus, and ring. Half-duplex communications exchange
data in one direction at a time. Full-duplex sends and receives data simultaneously. Two interconnected interfaces must use the same
duplex mode or there will be a duplex mismatch creating inefficiency and latency on the link. Ethernet LANs and WLANs are examples of
multi-access networks. A multi-access network is a network that can have multiple nodes accessing the network simultaneously. Some
multi-access networks require rules to govern how devices share the physical media. There are two basic access control methods for
shared media: contention-based access and controlled access. In contention-based multi-access networks, all nodes are operating in
half-duplex. There is a process if more than one device transmits at the same time. Examples of contention-based access methods
include: CSMA/CD for bus-topology Ethernet LANs and CSMA/CA for WLANs.

Data Link Frame


## Bagian 23
<!-- 2026-12-03 20:45:43 -->

CenuUdl InLerrnNgOlary UEVICE. PNYSICIdI LAIN LOPUIOYIES INCIUUE. Sidi, EXLENUCU Sid, DUS, dig Ing. Adii-GUPIEX CONNTUNICAUONS Exchange
data in one direction at a time. Full-duplex sends and receives data simultaneously. Two interconnected interfaces must use the same
duplex mode or there will be a duplex mismatch creating inefficiency and latency on the link. Ethernet LANs and WLANs are examples of
multi-access networks. A multi-access network is a network that can have multiple nodes accessing the network simultaneously. Some
multi-access networks require rules to govern how devices share the physical media. There are two basic access control methods for
shared media: contention-based access and controlled access. In contention-based multi-access networks, all nodes are operating in
half-duplex. There is a process if more than one device transmits at the same time. Examples of contention-based access methods
include: CSMA/CD for bus-topology Ethernet LANs and CSMA/CA for WLANs.
Data Link Frame
The data link layer prepares the encapsulated data (usually an IPv4 or IPv6 packet) for transport across the local media by encapsulating
it with a header and a trailer to create a frame. The data link protocol is responsible for NIC-to-NIC communications within the same
network. There are many different data link layer protocols that describe data link layer frames, each frame type has three basic parts:
header, data, and trailer. Unlike other encapsulation protocols, the data link layer appends information in the trailer. There is no one frame
structure that meets the needs of all data transportation across all types of media. Depending on the environment, the amount of control
information needed in the frame varies to match the access control requirements of the media and logical topology. Frame fields include:
frame start and stop indicator flags, addressing, type, control, data, and error detection. The data link layer provides addressing used to
transport a frame across shared local media. Device addresses at this layer are physical addresses. Data link layer addressing is
contained within the frame header and specifies the frame destination node on the local network. The data link layer address is only used
for local delivery. In a TCP/IP network, all OSI Layer 2 protocols work with IP at OSI Layer 3. However, the Layer 2 protocol used depends
on the logical topology and the physical media. Each protocol performs media access control for specified Layer 2 logical topologies. The
Layer 2 protocol that is used for a particular network topology is determined by the technology used to implement that topology. Data link
layer protocols include: Ethernet, 802.11 Wireless, PPP, HDLC, and Frame Relay.
y ‘ PRA Na "3 » a ~ Tera It b - “ui
S| a A s 3 8 — “= - » 7 4 " ;
es | : , ’ 4 Sah “ Ng: Pi |
he. , *\ e a 2, = ‘4 1 5.
> * ' "2
i Ta a 1 2 - - : = -


## Bagian 24
<!-- 2026-12-03 20:45:50 -->

.. S1 IM TH MEI sang, aw waw w aw
< @ >
Question 1
What identifier is used at the data link layer to uniquely identify an Ethernet device?
© MAC address
© _ TCP port number
O UDP port number
O Sequence number
DIP address
1 of 14 Questions
Skip All Skip Question Submit


## Bagian 25
<!-- 2026-12-03 20:46:04 -->

.. S1 IM TH MEI sang, aw waw w aw
IN >
Question 2
What attribute of a NIC would place it at the data link layer of the OSI model?
O TCP/IP protocol stack
© MAC address
DIP address
O RJ-45 port
© Attached Ethernet cable
2 of 14 Questions
Skip All Skip Question Submit


## Bagian 26
<!-- 2026-12-03 20:46:19 -->

—. S1 EEC MEST es. UG! www au av eee
«ae B »
Question 3
Which two engineering organizations define open standards and protocols that apply to the data link layer? (Choose two.)
0 International Telecommunication Union (ITU)
0 Internet Assigned Numbers Authority (IANA)
0 Internet Society (ISOC)
0 Electronic Industries Alliance (EIA)
0 Institute of Electrical and Electronics Engineers (IEEE)
3 of 14 Questions
Skip All Skip Question Submit


## Bagian 27
<!-- 2026-12-03 20:46:32 -->

.. S1 IM TH MEI sang, aw waw w aw
€ Jar} {a2} jas aa >
Question 4
What is true concerning physical and logical topologies?
O Physical topologies are concerned with how a network transfers frames.
O Physical topologies display the IP addressing scheme of each network.
O The logical topology is always the same as the physical topology.
O Logical topologies refer to how a network transfers data between devices.
4 of 14 Questions
Skip All Skip Question Submit


## Bagian 28
<!-- 2026-12-03 20:46:41 -->

4 . 4
| It | , acu 3 o wr!
i $ t . ei $
: J | / 4 . Pi 2 ° o>. P eo. -< |
. ° &
| 4 an Lan OE 4
€ Jar} {a2} jas aa >
Question 4
What is true concerning physical and logical topologies?
O Physical topologies are concerned with how a network transfers frames.
O Physical topologies display the IP addressing scheme of each network.
O The logical topology is always the same as the physical topology.
O Logical topologies refer to how a network transfers data between devices.


## Bagian 29
<!-- 2026-12-03 20:46:57 -->

Li } | .
| It | , ary "8, o wry “aa
i . > e- Pr
. f i | “a 3 . te. oF , |
3 / - 4 ae " S |
i -~ wa a na bes |
i fr ~ ee Td i - | ,
P / a = - . . 4 \
| e ©
| & | 1 Ti 2 " -— a
| i , ' in » .
| | J 4 " =? 1 = N\ P
€ Jar} {a2} jas aa >
Question 4
What is true concerning physical and logical topologies?
ysical topologies are concerned with how a network transfers frames.
Physical logi d with hi k fers fr:
O Physical topologies display the IP addressing scheme of each network.
O The logical topology is always the same as the physical topology.
O Logical topologies refer to how a network transfers data between devices.


## Bagian 30
<!-- 2026-12-03 20:47:34 -->

.. S1 IM TH MEI sang, aw waw w aw
€ Jar} {a2} Jas} Jaa (3 >
Question 5
What method is used to manage contention-based access on a wireless network?
O Priority ordering
© Token passing
O CSMA/CA
O CSMA/CD
5 of 14 Questions
Skip All Skip Question Submit


## Bagian 31
<!-- 2026-12-03 20:47:38 -->

.. S1 IM TH MEI sang, aw waw w aw
€ [ar] (ae) (as) fa) RI >
Question 4
What is true concerning physical and logical topologies?
O Physical topologies are concerned with how a network transfers frames.
O Physical topologies display the IP addressing scheme of each network.
O The logical topology is always the same as the physical topology.
| © Logical topologies refer to how a network transfers data between devices. |
4 of 14 Questions
Skip All Skip Question | Submit


## Bagian 32
<!-- 2026-12-03 20:47:55 -->

.. S1 IM TH MEI sang, aw waw w aw
« Ian) (az) (as) (as) KR >
Question 5
What method is used to manage contention-based access on a wireless network?
O Priority ordering
© Token passing
| © CSMA/CA N
O CSMA/CD
5 of 14 Questions
Skip All Skip Question Submit


## Bagian 33
<!-- 2026-12-03 20:47:59 -->

.. S1 IM TH MEI sang, aw waw w aw
< (a (=) (=) (=) | ?
Ouestion 6
A technician has been asked to develop a physical topology for a network that provides a high level of redundancy. Which physical
topology reguires that every node is attached to every other node on the network?
| © Star |
O © Hierarchical
© Bus
O Ring
0 Mesh
6 of 14 Questions
Skip All Skip Question Submit


## Bagian 34
<!-- 2026-12-03 20:48:03 -->

.. S1 IM TH MEI sang, aw waw w aw
€ Jar) {a2| {a3} (aa) (es) (B >
Question 6
A technician has been asked to develop a physical topology for a network that provides a high level of redundancy. Which physical
topology requires that every node is attached to every other node on the network?
© Star
O © Hierarchical
© Bus
O Ring
0 Mesh
6 of 14 Questions
Skip All Skip Question Submit


## Bagian 35
<!-- 2026-12-03 20:48:31 -->

.. S1 IM TH MEI sang, aw waw w aw
€ {ar {a2| {as} (aa) (as) (ae) [i >
Question 7
Which statement describes the half-duplex mode of data transmission?
O Data that is transmitted over the network flows in both directions at the same time.
O Data that is transmitted over the network flows in one direction to many different destinations simultaneously.
O Data that is transmitted over the network can only flow in one direction.
O Data that is transmitted over the network flows in one direction at a time.
7 of 14 Questions
Skip All Skip Question Submit


## Bagian 36
<!-- 2026-12-03 20:49:05 -->

.. S1 IM TH MEI sang, aw waw w aw
€ Jar) {a2| {a3} (aa) (as) (ae) fa) KI >
Question 8
Which is a function of the Logical Link Control (LLC) sublayer?
O To accept segments and package them into data units that are called packets
O To define the media access processes that are performed by the hardware
O To provide data link layer addressing
O To identify which network layer protocol is being used
8 of 14 Questions
Skip All Skip Question Submit


## Bagian 37
<!-- 2026-12-03 20:49:17 -->

.. S1 IM TH MEI sang, aw waw w aw
€ (ar) {a2| {a3} {as} [a5] {as} (aa) {as} BR} >
Question 9
Which data link layer media access control method does Ethernet use with legacy Ethernet hubs?
O Token passing
© | Turn taking
O CSMA/CD
© Determinism
9 of 14 Questions
Skip All Skip Question Submit


## Bagian 38
<!-- 2026-12-03 20:49:24 -->

LA Mr ORY: sg. sees Pe |
€ Jar) {a2| {a3} (aa) [as] (as) [a7] (as) (ae) BB >
Question 10
What are the two sublayers of the OSI model data link layer? (Choose two.)
0 Physical
O internet
oO uc
0 Network access
O mac
0 Transport
10 of 14 Questions
Skip All Skip Question Submit


## Bagian 39
<!-- 2026-12-03 20:49:57 -->

— 5 MI IU. Mayat aura 1." www jawa “Au “NI
€ (ar) {a2| {as} {as} (as) {as} (aa) {as} {ae} far} Bi >
Question 11
Which layer of the OSI model is responsible for specifying the encapsulation method used for specific types of media?
O Physical
© _ Transport
O Application
© _ Datalink
11 of 14 Questions
Skip All Skip Question Submit


## Bagian 40
<!-- 2026-12-03 20:50:36 -->

— 5 MI IU. Mayat aura 1." www jawa “Au “NI
€ {ar| (az {a3} {as} (as) (as) [a7] (as) {a2} lan [arn] iB >
Question 12
What type of physical topology can be created by connecting all Ethernet cables to a central device?
0 Mesh
O Ring
© Star
© Bus
12 of 14 Questions
Skip All Skip Question Submit


## Bagian 41
<!-- 2026-12-03 20:50:46 -->

— 5 MI IU. Mayat aura 1." www jawa “Au “NI
X Jail faz! fas} {aa} fas} a6} {a7} Jas! jaa} jaro aril fara arg >
Question 13
What are two services performed by the data link layer of the OSI model? (Choose two.)
0 It fragments data packets into the MTU size.
0 It accepts Layer 3 packets and encapsulates them into frames.
0 It monitors the Layer 2 communication by building a MAC address table.
0 It determines the path to forward packets.
0 It provides media access control and performs error detection.
13 of 14 Questions
Skip All Skip Question Submit


## Bagian 42
<!-- 2026-12-03 20:50:50 -->

—. MY IM 0. 4 8"S)..239"9s 1 nara Uu" aw jaw kw ja
« Ian) (az) (as) (as) (as) (as) (ar) (as) (aa) (ang fan fora] iB >
Question 12
What type of physical topology can be created by connecting all Ethernet cables to a central device?
DO Mesh
O Ring
O Bus
12 of 14 Questions
Skip All Skip Question | Submit


## Bagian 43
<!-- 2026-12-03 20:51:10 -->

— 5 MI IU. Mayat aura 1." www jawa “Au “NI
€ larl |az| jas} Jaal |as| jas) jaz} jas} jae} jaro far} farz ais au >
Question 14
Although CSMA/CD is still a feature of Ethernet, why is it no longer necessary?
O The use of full-duplex capable Layer 2 switches
O The development of half-duplex switch operation
O The use of CSMA/CA
O The virtually unlimited availability of IPv6 addresses
O The use of Gigabit Ethernet speeds
14 of 14 Questions
Skip All Skip Question Submit


## Bagian 44
<!-- 2026-12-03 20:51:22 -->

— 5 MI IU. Mayat aura 1." www jawa “Au “NI
< [a1] {a2} [a3] (aa (os) (as) ar) (as) [22] (eng) fan) |ang fana) (ana) MERE >
(a
You have scored 71%.
Congratulations, you have passed the exam.
Review Assessment

