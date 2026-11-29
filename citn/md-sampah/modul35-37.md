
## Bagian 1
<!-- 2026-11-25 20:55:30 -->

3.5.1 The Benefits of Using a Layered Model
You cannot actually watch real packets travel across a real network, the way you can watch the components of a car being put together
on an assembly line. so, it helps to have a way of thinking about a network so that you can imagine what is happening. A model is useful
in these situations.
Complex concepts such as how a network operates can be difficult to explain and understand. For this reason, a layered model is used to
modularize the operations of a network into manageable layers.
These are the benefits of using a layered model to describe network protocols and operations:
- Assisting in protocol design because protocols that operate at a specific layer have defined information that they act upon and a
defined interface to the layers above and below
- Fostering competition because products from different vendors can work together
- Preventing technology or capability changes in one layer from affecting other layers above and below
- Providing a common language to describe networking functions and capabilities
As shown in the figure, there are two layered models that are used to describe network operations:
. Open System Interconnection (OSI) Reference Model
- TCP/IP Reference Model
A networking model is only a
(M1 representation of a network operation. "1
= | The model is not the actual network. aa


## Bagian 2
<!-- 2026-11-25 20:56:07 -->

. Open System Interconnection (OSI) Reference Model
- TCP/IP Reference Model
A networking model is only a
representation of a network operation. a ng
a ~ The model is not the actual network. —
() 2
“
- 4, : — 2S —— us
=P 3 ><
KP Le ae. Ein
 v——  ——
OSI Model TCP/IP Protocol Suite TCP/IP Model
Application
———— IPv4, IPv6, S|


## Bagian 3
<!-- 2026-11-25 20:56:10 -->

CF | IE“ SF”
www —
OSI Model TCP/IP Protocol Suite TCP/IP Model
Application
IPv4, IPv6
, , Internet
Ethernet, WLAN, SONET, SDH Network Access
Physical

ai a aj eee eee: co j X5. 's Ia


## Bagian 4
<!-- 2026-11-25 20:56:15 -->

3.5.2 The OSI Reference Model
The OSI reference model provides an extensive list of functions and services that can occur at each layer. This type of model provides
consistency within all types of network protocols and services by describing what must be done at a particular layer, but not prescribing
how it should be accomplished.
It also describes the interaction of each layer with the layers directly above and below. The TCP/IP protocols discussed in this course are
structured around both the OSI and TCP/IP models. The table shows details about each layer of the OSI model. The functionality of each
layer and the relationship between layers will become more evident throughout this course as the protocols are discussed in more detail.
OSI Model Rn
Description
Layer
vs The application layer contains protocols used for process-to-process communications
Application PP y p p P .
6- The presentation layer provides for common representation of the data transferred between application layer
Presentation services.
5 - Session The session layer provides services to the presentation layer to organize its dialogue and to manage data
exchange.
The transport layer defines services to segment, transfer, and reassemble the data for individual communications
4 - Transport .
between the end devices.


## Bagian 5
<!-- 2026-11-25 20:57:06 -->

OSI Model _—_
Description
Layer
— The application layer contains protocols used for process-to-process communications.
Application
6- The presentation layer provides for common representation of the data transferred between application layer
Presentation services.
5 - Session The session layer provides services to the presentation layer to organize its dialogue and to manage data
exchange.
The transport layer defines services to segment, transfer, and reassemble the data for individual communications
4 - Transport .
between the end devices.
The network layer provides services to exchange the individual pieces of data over the network between
3 - Network 7 7 :
identified end devices.
. The data link layer protocols describe methods for exchanging data frames between devices over a common
2 - Data Link :
media
1 - Physical The physical layer protocols describe the mechanical, electrical, functional, and procedural means to activate,
y maintain, and de-activate physical connections for a bit transmission to and from a network device.
Note: Whereas the TCP/IP model layers are referred to only by name, the seven OSI model layers are more often referred to by number


## Bagian 6
<!-- 2026-11-25 20:57:35 -->

The transport layer defines services to segment, transfer, and reassemble the data for individual communications
4 - Transport 2
between the end devices.
The network layer provides services to exchange the individual pieces of data over the network between
3 - Network 2 2 5
identified end devices.
. The data link layer protocols describe methods for exchanging data frames between devices over a common
2 - Data Link 2
media
1 - Physical The physical layer protocols describe the mechanical, electrical, functional, and procedural means to activate,
y maintain, and de-activate physical connections for a bit transmission to and from a network device.
Note: Whereas the TCP/IP model layers are referred to only by name, the seven OSI model layers are more often referred to by number
rather than by name. For instance, the physical layer is referred to as Layer 1 of the OSI model, data link layer is Layer2, and so on.
1 - =e —-. . ]
| an 0 Ba
J 1 us fz es 3 Bid ani
1/ ‘ mor . >_ MEN ” .
C1 J >. MA 2 : TA 3 J .
K 4 ‘ , -
ee Ta © =, f ‘4
| > . i |


## Bagian 7
<!-- 2026-11-25 20:57:38 -->

3.5.3 The TCP/IP Protocol Model
The TCP/IP protocol model for internetwork communications was created in the early 1970s and is sometimes referred to as the internet
model. This type of model closely matches the structure of a particular protocol suite. The TCP/IP model is a protocol model because it
describes the functions that occur at each layer of protocols within the TCP/IP suite. TCP/IP is also used as a reference model. The table
shows details about each layer of the TCP/IP model.

TCP/IP Model Layer Description

4 - Application Represents data to the user, plus encoding and dialog control.

3 - Transport Supports communication between various devices across diverse networks.

2 - Internet Determines the best path through the network.

1 - Network Access Controls the hardware devices and media that make up the network.
The definitions of the standard and the TCP/IP protocols are discussed in a public forum and defined in a publicly available set of IETF


## Bagian 8
<!-- 2026-11-25 20:58:56 -->

4 - Application Represents data to the user, plus encoding and dialog control.
3 - Transport Supports communication between various devices across diverse networks.
2 - Internet Determines the best path through the network.
1 - Network Access Controls the hardware devices and media that make up the network.
The definitions of the standard and the TCP/IP protocols are discussed in a public forum and defined in a publicly available set of IETF
RFCs. An RFC is authored by networking engineers and sent to other IETF members for comments.
gg | rd w a ™ 7 yo g
ag , | TT) » ~ + 2 1
| ‘ | . , " 1 ” —, Fy,
> “ hp
1 ( A | —
| j ' | as ae - ~ “NG pe |
; t wr « » - . C ™ ‘ai
| k i. “5 ka . ~ | Sa. >a fir. « 4
hg , eo “ 4 © a Po " | “
S| " Ga Q > —1 4
( “Pe : , ’ © Tg ui ~~~ Pi y
> » ‘ . i
PM = W.


## Bagian 9
<!-- 2026-11-25 20:58:59 -->

3.5.4 OSI and TCP/IP Model Comparison
The protocols that make up the TCP/IP protocol suite can also be described in terms of the OSI reference model. In the OSI model, the
network access layer and the application layer of the TCP/IP model are further divided to describe discrete functions that must occur at
these layers.
At the network access layer, the TCP/IP protocol suite does not specify which protocols to use when transmitting over a physical
medium; it only describes the handoff from the internet layer to the physical network protocols. OSI Layers 1 and 2 discuss the necessary
procedures to access the media and the physical means to send data over a network.
OSI Model TCP/IP Model

7 Application

6 Presentation Application

5 Session |


## Bagian 10
<!-- 2026-11-25 20:59:08 -->

OSI Model TCP/IP Model
7 onicaton | Application
6 Presentation | Presentation Application
ee
4 Transport | Transport
“www an
3 Network | Internet
—_—_—_—_—_—_—_—_—_———————————
2 Data Link
Network Access
1 Physical |
—_—_—_—_—_ ne =. _ —_—— ee =  .
The key similarities are in the transport and network layers; however, the two models differ in how they relate to the layers above and below each layer:


## Bagian 11
<!-- 2026-11-25 20:59:31 -->

(“ Network Access
1 Physical |
1...
The key similarities are in the transport and network layers: however, the two models differ in how they relate to the layers above and below each layer:
« OSI Layer 3, the network layer, maps directly to the TCP/IP internet layer. This layer is used to describe protocols that address and route messages through an
intemetwork.
« OSI Layer 4, the transport layer, maps directly to the TCP/IP transport layer. This layer describes general services and functions that provide ordered and
reliable delivery of data between source and destination hosts.
« The TCP/IP application layer includes several protocols that provide specific functionality to a variety of end user applications. The OSI model Layers 5, 6, and 7
are used as references for application software developers and vendors to produce applications that operate on networks.
« Both the TCP/IP and OSI models are commonly used when referring to protocols at various layers. Because the OSI model separates the data link layer from the
physical layer, it is commonly used when referring to these lower layers.
. 5 a ~w - 5 ae a -
1 p $ | ia , 1 - 7 il /
1 , va $ \ .. . A
, 13 = > $ Li * em: 7
|| Ps | ‘ , ‘ "4
1 ‘ , AN 3
— 4 |. 1 =
— > S ui | = - - . - -—, f
1/ ‘ 1 “NT » N Se ~ 4 lal i . Pe
Cus pa ~ » > ™ 1? ts
. s " - Ld
> “ 1 N 3-5
LX . 2


## Bagian 12
<!-- 2026-11-25 20:59:34 -->

3.5.5 Packet Tracer - Investigate the TCP/IP and OSI Models in
Action
This simulation activity is intended to provide a foundation for understanding the TCP/IP protocol suite and the relationship to the OSI
model. Simulation mode allows you to view the data contents being sent across the network at each layer.
As data moves through the network, it is broken down into smaller pieces and identified so that the pieces can be put back together
when they arrive at the destination. Each piece is assigned a specific name and is associated with a specific layer of the TCP/IP and OSI
models. The assigned name is called a protocol data unit (PDU). Using Packet Tracer simulation mode, you can view each of the layers
and the associated PDU. The following steps lead the user through the process of reguesting a web page from a web server by using the
web browser application available on a client PC.
Even though much of the information displayed will be discussed in more detail later, this is an opportunity to explore the functionality of
Packet Tracer and be able to visualize the encapsulation process.

B Investigate the TCP-IP and OSI Models in Action % Investigate the TCP-IP and OSI Models in Action


## Bagian 13
<!-- 2026-11-25 20:59:49 -->

3.6.1 Segmenting Messages

Knowing the OSI reference model and the TCP/IP protocol model will come in handy when you learn about how data is encapsulated as it
moves across a network. It is not as simple as a physical letter being sent through the mail system.

In theory, a single communication, such as a video or an email message with many large attachments, could be sent across a network
from a source to a destination as one massive, uninterrupted stream of bits. However, this would create problems for other devices
needing to use the same communication channels or links. These large streams of data would result in significant delays. Further, if any
link in the interconnected network infrastructure failed during the transmission, the complete message would be lost and would have to
be retransmitted in full.

A better approach is to divide the data into smaller, more manageable pieces to send over the network. Segmentation is the process of
dividing a stream of data into smaller units for transmissions over the network. Segmentation is necessary because data networks use the
TCP/IP protocol suite send data in individual IP packets. Each packet is sent separately, similar to sending a long letter as a series of
individual postcards. Packets containing segments for the same destination can be sent over different paths.

This leads to segmenting messages having two primary benefits:

- Increases speed - Because a large data stream is segmented into packets, large amounts of data can be sent over the network
without tying up a communications link. This allows many different conversations to be interleaved on the network called
multiplexing.

- Increases efficiency -If a single segment is fails to reach its destination due to a failure in the network or network congestion, only
that segment needs to be retransmitted instead of resending the entire data stream.

Click each button in the figure to view the animations of segmentation and multiplexing.


## Bagian 14
<!-- 2026-11-25 21:00:55 -->

Segmentation Multiplexing


## Bagian 15
<!-- 2026-11-25 21:01:17 -->

3.6.2 Seguencing
The challenge to using segmentation and multiplexing to transmit messages across a network is the level of complexity that is added to
the process. Imagine if you had to send a 100-page letter, but each envelope could only hold one page. Therefore, 100 envelopes would
be required and each envelope would need to be addressed individually. It is possible that the 100-page letter in 100 different envelopes
arrives out-of-order. Consequently, the information in the envelope would need to include a sequence number to ensure that the receiver
could reassemble the pages in the proper order.
In network communications, each segment of the message must go through a similar process to ensure that it gets to the correct
destination and can be reassembled into the content of the original message, as shown in the figure. TCP is responsible for sequencing
the individual segments.
PA Multiple pieces are labeled for easy direction and
re-assembly.
na EA KD | 30 | KAA AN


## Bagian 16
<!-- 2026-11-25 21:01:53 -->

a
, Nasa are labeled for easy direction and |
«
SPK og
Labeling provides for ordering and assembling the


## Bagian 17
<!-- 2026-11-25 21:01:58 -->

3.6.3 Protocol Data Units
As application data is passed down the protocol stack on its way to be transmitted across the network media, various protocol
information is added at each level. This is known as the encapsulation process.
Note: Although the UDP PDU is called datagram, IP packets are sometimes also referred to as IP datagrams.
The form that a piece of data takes at any layer is called a protocol data unit (PDU). During encapsulation, each succeeding layer
encapsulates the PDU that it receives from the layer above in accordance with the protocol being used. At each stage of the process, a
PDU has a different name to reflect its new functions. Although there is no universal naming convention for PDUs, in this course, the PDUs
are named according to the protocols of the TCP/IP suite. The PDUs for each form of data are shown in the figure.
/ Passing down the stack. )
Email Data
Data
sn | om | om |
Transport
GB | soe |


## Bagian 18
<!-- 2026-11-25 21:02:28 -->

Passing down the stack.
= a
ara Segment
header Data
Network Transport
header header
aa er
Frame Network | ‘Transport Frame _ Frame
header header header trailer (medium dependent)
1100010101000101100101001010101001 Nan
« Data - The general term for the PDU used at the application layer
« Segment - Transport layer PDU
« Packet - Network layer PDU
« Frame - Data Link layer PDU
« Bits - Phvsical laver PDU used when nhvsicallv transmittina data over the medium


## Bagian 19
<!-- 2026-11-25 21:02:31 -->

SEES A cael
Transport Ss
egment
"— ii
Network Transport
header header
aa ——_
Frame Network Transport Frame 1 Frame
header header header trailer (medium dependent)
1100010101000101100101001010101001 Nan
« Data - The general term for the PDU used at the application layer
« Segment - Transport layer PDU
« Packet - Network layer PDU
« Frame - Data Link layer PDU
- Bits - Physical layer PDU used when physically transmitting data over the medium
Note: If the Transport header is TCP. then it is a segment. If the Transport header is UDP then it is a datagram.


## Bagian 20
<!-- 2026-11-25 21:02:37 -->

3.6.4 Encapsulation Example
When messages are being sent on a network, the encapsulation process works from top to bottom. At each layer, the upper layer
information is considered data within the encapsulated protocol. For example, the TCP segment is considered data within the IP packet.
You saw this animation previously in this module. This time, click Play and focus on the encapsulation process as a web server sends a
web page to a web client.
Einemet TIP | ror | Data |
User Data
TCP Segment
IP Packet


## Bagian 21
<!-- 2026-11-25 21:03:44 -->

3.6.5 De-encapsulation Example
This process is reversed at the receiving host and is known as de-encapsulation. De-encapsulation is the process used by a receiving
device to remove one or more of the protocol headers. The data is de-encapsulated as it moves up the stack toward the end-user
application.
You saw this animation previously in this module. This time, click Play and focus on the de-encapsulation process.
EL 53 |
I | User Data
TCP Segment
IP Packet
Ethernet Frame


## Bagian 22
<!-- 2026-11-25 21:03:57 -->

| BL BM PABA ee AYU Tan sm vw www

Ouestion 1
What is the process of dividing a large data stream into smaller pieces prior to transmission?

© _ Duplexing

O _ Sequencing

O Multiplexing

©O _ Segmentation

1 of 4 Questions
Skip All Skip Question Submit


## Bagian 23
<!-- 2026-11-25 21:04:21 -->

II BM EVGA eee Sang ———oovoo jjuw
< lal & >
Question 2
What is the PDU associated with the transport layer?
O Frame
O Bits
O Packet
©O Segment
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 24
<!-- 2026-11-25 21:04:37 -->

El Ee) EGG ee IU Tea ee ea
< la) ag >
Question 2
What is the PDU associated with the transport layer?
O Frame
O Bits
O Packet
| @© Segment N
2 of 4 Questions
Skip All Skip Question (Submit)


## Bagian 25
<!-- 2026-11-25 21:04:39 -->

| BL BM PABA ee AYU Tan sm vw www
K ja |a2 >
Question 3
Which protocol stack layer encapsulates data into frames?
O _ Network
O Application
© _ Data link
© __ Transport
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 26
<!-- 2026-11-25 21:05:33 -->

| BL BM PABA ee AYU Tan sm vw www
K Jail {a2} jas ae >
Question 4
What is the name of the process of adding protocol information to data as it moves down the protocol stack?
O _ Encapsulation
O _ Sequencing
©O _ Segmentation
©  De-encapsulation
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 27
<!-- 2026-11-25 21:05:52 -->

| . =.
< @ >

Question 1
What is the process of dividing a large data stream into smaller pieces prior to transmission?

O Multiplexing

O _ Segmentation

© _ Duplexing

O _ Sequencing

1 of 4 Questions
Skip All Skip Question Submit


## Bagian 28
<!-- 2026-11-25 21:06:11 -->

K lal jaz >

Question 3
Which protocol stack layer encapsulates data into frames?

O Application

© _ Datalink

© __ Transport

O _ Network

3 of 4 Questions
Skip All Skip Question Submit


## Bagian 29
<!-- 2026-11-25 21:06:17 -->

} | |. 4 - ae ‘ » “
| kh » } - i . =
< far} laz| |as ae >
Question 4
What is the name of the process of adding protocol information to data as it moves down the protocol stack?
© _ De-encapsulation
| O _ Encapsulation |
©O _ Segmentation
O _ Sequencing
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 30
<!-- 2026-11-25 21:06:23 -->

Oi Minang | Ba daan 3
K Jar {a2} Jas| Jaa | ResuitPage >
100%

You have scored 100%.

Congratulations, you have passed the exam.


## Bagian 31
<!-- 2026-11-25 21:06:33 -->

3.7.1 Addresses
As you just learned, it is necessary to segment messages in a network. But those segmented messages will not go anywhere if they are
not addressed properly. This topic gives an overview of network addresses. You will also get the chance to use the Wireshark tool, which
will help you to ‘view’ network traffic.
The network and data link layers are responsible for delivering the data from the source device to the destination device. As shown in the
figure, protocols at both layers contain a source and destination address, but their addresses have different purposes:
- Network layer source and destination addresses - Responsible for delivering the IP packet from the original source to the final
destination, which may be on the same network or a remote network.
- Data link layer source and destination addresses - Responsible for delivering the data link frame from one network interface card
(NIC) to another NIC on the same network.
Physical Data Link Upper Layers
Timing and Destination and Destination and Destination and Encoded
synchronization source physical source logical source process application data
bits addresses network addresses number (ports)


## Bagian 32
<!-- 2026-11-25 21:08:04 -->

- Network layer source and destination addresses - Responsible for delivering the IP packet from the original source to the final
destination, which may be on the same network or a remote network.

- Data link layer source and destination addresses - Responsible for delivering the data link frame from one network interface card
(NIC) to another NIC on the same network.

Physical Data Link Upper Layers
Timing and Destination and Destination and Destination and Encoded
synchronization source physical source logical source process application data
bits addresses network addresses number (ports)
Ta TN Nana Mati,” 555 wait
3 } : s 3" % ba a ~y —: “
‘ee , " © a = "4 A 4
2 - . '-
es" = ie


## Bagian 33
<!-- 2026-11-25 21:08:08 -->

3.7.2 Layer 3 Logical Address
An IP address is the network layer, or Layer 3, logical address used to deliver the IP packet from the original source to the final
destination, as shown in the figure.
Original Source
Final
Destination
a P
>= >t
F mr R1 Pa R2 rr [=]
I. IP Packet IP Packet IP Packet |
- aa ey’ Web Server
172.16.1.99
PC1
192.168.1.110
Layer 3 IP Packet
Source IP Destination IP
192.168.1.110 172.16.1.99
SS


## Bagian 34
<!-- 2026-11-25 21:10:31 -->

An IP address is the network layer, or Layer 3, logical address used to deliver the IP packet from the original source to the final
destination, as shown in the figure.
Original Source .
Final
Destination
a
>= >t
Fr rr R1 usg R2 Da [=]
I. IP Packet IP Packet IP Packet |
172.16.1.99
PC1
192.168.1.110
Layer 3 IP Packet
Source IP Destination IP
192.168.1.110 172.16.1.99
SS
The IP packet contains two IP addresses:
- Source IP address - The IP address of the sending device, which is the original source of the packet.


## Bagian 35
<!-- 2026-11-25 21:11:54 -->

N Layer 3 IP Packet /
Source IP Destination IP
192.168.1.110 172.16.1.99
SS
The IP packet contains two IP addresses:
- Source IP address - The IP address of the sending device, which is the original source of the packet.
- Destination IP address - The IP address of the receiving device, which is the final destination of the packet.
The IP addresses indicate the original source IP address and final destination IP address. This is true whether the source and destination
are on the same IP network or different IP networks.
An IP address contains two parts:
- Network portion (IPv4) or Prefix (IPv6) - The left-most part of the address that indicates the network in which the IP address is a
member. All devices on the same network will have the same network portion of the address.
- Host portion (IPv4) or Interface ID (IPv6) - The remaining part of the address that identifies a specific device on the network. This
portion is unique for each device or interface on the network.
Note: The subnet mask (IPv4) or prefix-length (IPv6) is used to identify the network portion of an IP address from the host portion.


## Bagian 36
<!-- 2026-11-25 21:12:01 -->

3.7.3 Devices on the Same Network
In this example we have a client computer, PC1, communicating with an FTP server on the same IP network.
- Source IPv4 address - The IPv4 address of the sending device, the client computer PC1: 192 .168.1.110.
- Destination IPv4 address - The IPv4 address of the receiving device, FTP server: 192.168.1.9.
Notice in the figure that the network portion of the source IPv4 address and the network portion of the destination IPv4 address are the
same and therefore: the source and destination are on the same network.
Data Link Network Layer
Ethernet Frame Header IP Packet Header
Na ma
cc-cc-cc-cc-cc-cc Jaa-aa-aa-aa-aa-aa| Network : Host ee Mana
192.168.1. : 110 192.168.1. : te)
PC1
192.168.1.110
GE AA_AA_AA-_AA-AA-AA


## Bagian 37
<!-- 2026-11-25 21:12:32 -->

Data Link Network Layer
Ethernet Frame Header IP Packet Header
Na ma
cc-cc-cc-cc-cc-cc Jaa-aa-aa-an-aa-aa| Network : Host ee Mana
192.168.1. : 110 192.168.1. : te)
PC1
192.168.1.110
AA-AA-AA-AA-AA-AA
| j
FTP Server
192.168.1.9
CC-CC-CC-CC-CC-CC


## Bagian 38
<!-- 2026-11-25 21:12:43 -->

3.7.4 Role of the Data Link Layer Addresses - Same IP Network
When the sender and receiver of the IP packet are on the same network, the data link frame is sent directly to the receiving device. On an
Ethernet network, the data link addresses are known as Ethernet Media Access Control (MAC) addresses, as highlighted in the figure.
Data Link Network Layer
Ethernet Frame Header IP Packet Header
CC-CC-CC-CC-CC-CC | AA-AA-AA-AA-AA-AA Network : Host Network : Host
TA "PTP 192.168.1.: 110 192.168.1. : Ko)
PC1
192.168.1.110
j3 AA-AA-AA-AA-AA-AA
| j
\ i


## Bagian 39
<!-- 2026-11-25 21:12:59 -->

Data Link Network Layer
Ethernet Frame Header IP Packet Header
CC-CC-CC-CC-CC-CC | AA-AA-AA-AA-AA-AA Network Host Network : Host
tins "PTP 192.168.1.: 110 192.168.1. : Ko)
PC1
192.168.1.110
AA-AA-AA-AA-AA-AA
oo
FTP Server
192.168.1.9
CC-CC-CC-CC-CC-CC
MAC addresses are nhvsicallv embedded on the Fthernet NIC


## Bagian 40
<!-- 2026-11-25 21:13:05 -->

MAC addresses are physically embedded on the Ethernet NIC.
. Source MAC address - This is the data link address, or the Ethernet MAC address, of the device that sends the data link frame with
the encapsulated IP packet. The MAC address of the Ethernet NIC of PC1 is AA-AA-AA-AA-AA-AA, written in hexadecimal
notation.
- Destination MAC address - When the receiving device is on the same network as the sending device, this is the data link address
of the receiving device. In this example, the destination MAC address is the MAC address of the FTP server: CC-CC-CC-CC-CC-
CC, written in hexadecimal notation.
The frame with the encapsulated IP packet can now be transmitted from PC1 directly to the FTP server.
| LA “Pa bd 4 | 1
| LEED Tri rd a . a) 3.
MM 1 . ? _
, ‘ 4 - . : Li 3 _—
| | © i} ° “ > “ ‘
“ , cs
| ip -- 3 Ga
1 ' = 2 a * q OSS =
| J i] : } a "an Sie - NN = SS ar ”
i - ~~ d \
CL HN " » . _f
. ba “ ® - -
Cr , " Pa - = PF, F
| >» bs . . : i


## Bagian 41
<!-- 2026-11-25 21:13:10 -->

3.7.5 Devices on a Remote Network
But what are the roles of the network layer address and the data link layer address when a device is communicating with a device on a
remote network? In this example we have a client computer, PC1, communicating with a server, named Web Server, on a different IP
network.
; tt, | N Ap . e oe y/ es at
r | - ‘ £ - 3 . 2 . .
| || "3. ~~ PN ~ . ya
| a . « ra 6 3 =
\ ae 8 - > “eS | . z 1 ng d
\| © Ii 4 1 , ” 4 5 Fa
RA BN . — —— a
4 3 La 2 na 2 2
| J | oi? 3 ~<a G “ -
: r we 4 Tm 6 ™ a 1
. CI Y ‘ 1 ~ - 2 PA » : Tg - FA natal Tan ts - . .
i ms 5 '
> “
@i . ‘ : . - a at i


## Bagian 42
<!-- 2026-11-25 21:13:15 -->

3.7.6 Role of the Network Layer Addresses
When the sender of the packet is on a different network from the receiver, the source and destination IP addresses will represent hosts
on different networks. This will be indicated by the network portion of the IP address of the destination host.
- Source IPv4 address- The IPv4 address of the sending device, the client computer PC1: 192.168.1.110.
- Destination IPv4 address- The IPv4 address of the receiving device, the server, Web Server: 172.16.1.99.
Notice in the figure that the network portion of the source IPv4 address and destination IPv4 address are on different networks.
Data Link Network Layer
Ethernet Frame Header IP Packet Header
| | om
Network : Device Network : Device
11-11-11-11-11-11]AA-AA-AA-AA-AA-AA 192.168.1.; 110 172161. : 99
——#
PC1 R1 R2 Web S
So ee ee 192 16811 1721611 seen Server


## Bagian 43
<!-- 2026-11-25 21:13:20 -->

Data Link Network Layer
Ethernet Frame Header IP Packet Header
| maen | sewa | same
Network : Device Network : Device

meranti AA-AA-AA-AA-AA-AA 199.168.1.: 110 172161. : 99

R1 R2
PC1 Web Server

192.168.1.1 a2 Tests

11-11-11-11-11-11
AA-AA-AA-AA-AA-AA | | AB-CD-EF-12-34-56


## Bagian 44
<!-- 2026-11-25 21:13:36 -->

3.7.7 Role of the Data Link Layer Addresses - Different IP
Networks

When the sender and receiver of the IP packet are on different networks, the Ethernet data link frame cannot be sent directly to the
destination host because the host is not directly reachable in the network of the sender. The Ethernet frame must be sent to another
device known as the router or default gateway. In our example, the default gateway is R1. R1 has an Ethernet data link address that is on
the same network as PC1. This allows PC1 to reach the router directly.

- Source MAC address - The Ethernet MAC address of the sending device, PC1. The MAC address of the Ethernet interface of PC1
is AA-AA-AA-AA-AA-AA.

- Destination MAC address - When the receiving device, the destination IP address, is on a different network from the sending
device, the sending device uses the Ethernet MAC address of the default gateway or router. In this example, the destination MAC
address is the MAC address of the R1 Ethernet interface, 11-11-11-11-11-11. This is the interface that is attached to the same
network as PC1, as shown in the figure.

| Data Link Network Layer
| Ethernet Frame Header | | IP Packet Header |


## Bagian 45
<!-- 2026-11-25 21:13:42 -->

Data Link Network Layer
Ethernet Frame Header IP Packet Header
Network : Device Network : Device
11-11-11-11-11-11 JAA-AA-AA-AA-AA-AA £ 5
| 192.168.1. : 110 172161. : 99
——_-.:. OO
R1 R2
PC1 172.16.1.1 Web Server
192.168.1.1 Badak
192.168.1.110 22-22-22-22-22-22 172.16.1.99
11-11-11-11-11-11
AA-AA-AA-AA-AA-AA AB-CD-EF-12-34-56
P- — Peka KR a
4


## Bagian 46
<!-- 2026-11-25 21:13:49 -->

The Ethernet frame with the encapsulated IP packet can now be transmitted to R1. R1 forwards the packet to the destination, Web
Server. This may mean that R1 forwards the packet to another router or directly to Web Server if the destination is on a network
connected to R1.
Itis important that the IP address of the default gateway be configured on each host on the local network. All packets to a destination on
remote networks are sent to the default gateway. Ethernet MAC addresses and the default gateway are discussed in more detail in other
modules.
U 1 \ ‘ “ Gan 5... a >
wy | Wi > = |
. " ‘ | P 2 u ~
mal ) i. » Ha “tu. | uu % 4
| ‘ M.M 4“ . £ " ’ *
“ | . 4 , , 3 . $ > 4 ol
> “
CPO ja Ra « “& > TP f :
" h : ~ &


## Bagian 47
<!-- 2026-11-25 21:13:53 -->

3.7.8 Data Link Addresses
The data link Layer 2 physical address has a different role. The purpose of the data link address is to deliver the data link frame from one
network interface to another network interface on the same network.
Before an IP packet can be sent over a wired or wireless network, it must be encapsulated in a data link frame, so it can be transmitted
over the physical medium.

Click each button to view an illustration of how the data link layer addresses change at every hop from source to destination

Host to Router Router to Router Router to Server

Host to Router

Original Source Final
Destination


## Bagian 48
<!-- 2026-11-25 21:14:03 -->

Click each button to view an illustration of how the data link layer addresses change at every hop from source to destination
Host to Router Router to Router Router to Server
Host to Router
Original Source Final
Destination
TPT ~~
eee
ooo ri aa
2 | 13 2 | 13 2 | 13 Web Server
172.16.1.99
PC1 H_|___| (JH
192.168.1.110 |
_ Source IP Destination IP
Destination NIC 192.168.1.110 172.16.1.99
L2 Header L3 IP Packet


## Bagian 49
<!-- 2026-11-25 21:14:07 -->

Click each button to view an illustration of how the data link layer addresses change at every hop from source to destination
Host to Router Router to Router Router to Server

Router to Router

Original Source Final
Destination
~ get
Ia
a ——- &

2 | 13 L2 2 | 13 Web Server
pc1 172.16.1.99
192.168.1.110

_ Source IP Destination IP
Destination NIC 192.168.1.110 172.16.1.99
L2 Header L3 IP Packet


## Bagian 50
<!-- 2026-11-25 21:14:29 -->

Ld .
_ Source IP Destination IP
Destination NIC 192.168.1.110 172.16.1.99
L2 Header L3 IP Packet
As the IP packet travels from host-to-router, router-to-router, and finally router-to-host, at each point along the way the IP packet is
encapsulated in a new data link frame. Each data link frame contains the source data link address of the NIC card sending the frame, and
the destination data link address of the NIC card receiving the frame.
The Layer 2, data link protocol is only used to deliver the packet from NIC-to-NIC on the same network. The router removes the Layer 2
information as it is received on one NIC and adds new data link information before forwarding out the exit NIC on its way towards the final
destination.
The IP packet is encapsulated in a data link frame that contains the following data link information:
- Source data link address - The physical address of the NIC that is sending the data link frame.
- Destination data link address - The physical address of the NIC that is receiving the data link frame. This address is either the next
hop router or the address of the final destination device.
ag , . ‘ | : NN
(rt N , , k © “= 7
A N -


## Bagian 51
<!-- 2026-11-25 21:14:36 -->

As the IP packet travels from host-to-router, router-to-router, and finally router-to-host, at each point along the way the IP packet is
encapsulated in a new data link frame. Each data link frame contains the source data link address of the NIC card sending the frame, and
the destination data link address of the NIC card receiving the frame.
The Layer 2, data link protocol is only used to deliver the packet from NIC-to-NIC on the same network. The router removes the Layer 2
information as it is received on one NIC and adds new data link information before forwarding out the exit NIC on its way towards the final
destination.
The IP packet is encapsulated in a data link frame that contains the following data link information:
- Source data link address - The physical address of the NIC that is sending the data link frame.
- Destination data link address - The physical address of the NIC that is receiving the data link frame. This address is either the next
hop router or the address of the final destination device.
© ” m1 ,) |
iJ . Be c Keine is ~ a. ol
1/ ! “TN = Neer > ” .
Cif PM ry “ * 1 1. 4 ,
" K N . § “=> ~ 3
(re 4 , © “Se 7 ? Y
l " 2 5 Na f 3 3


## Bagian 52
<!-- 2026-11-25 21:14:43 -->

3.7.9 Lab - Install Wireshark

Wireshark is a software protocol analyzer, or "packet sniffer" application, used for network troubleshooting, analysis, software and

protocol development, and education. Wireshark is used throughout the course to demonstrate network concepts. In this lab, you will

download and install Wireshark.

B Install Wireshark

| K os 2 » cS SS re - Ina 1
ae: | ... 1 | ta Da .. —. ‘ ‘4 ~~ ‘
| » 1 || , “


## Bagian 53
<!-- 2026-11-25 21:14:49 -->

OE, 1 PAWN ee ree). 3.
3.7.10 Lab - Use Wireshark to View Network Traffic
In this lab, you will use Wireshark to capture and analyze traffic.
B Use Wireshark to View Network Traffic
| : t he 9 & wd 2 Sg NG , - |
Lir > ‘ 1 4 — ,} f : y


## Bagian 54
<!-- 2026-11-25 21:14:56 -->

| BL EB) EARN AYU Tan sm ee
Question 1
True or false? Frames exchanged between devices in different IP networks must be forwarded to a default gateway.
O True
O  False
1 of 6 Questions
Skip All Skip Question Submit


## Bagian 55
<!-- 2026-11-25 21:15:06 -->

| BL EB) EARN AYU Tan sm ee
< al & >
Question 2
True or false? The right-most part of an IP address is used to identify the network that a device belongs to.
O True
O  False
2 of 6 Questions
Skip All Skip Question Submit


## Bagian 56
<!-- 2026-11-25 21:15:16 -->

EL BM EBC eee Sang ———. oo jaw
K fail {a 3, >
Question 3
What is used to determine the network portion of an IPv4 address?
© MAC address
O Right-most part of the IP address
O Left-most part of the MAC address
© _ Subnet mask
3 of 6 Questions
Skip All Skip Question Submit


## Bagian 57
<!-- 2026-11-25 21:15:35 -->

| RP ; | ‘ 4 | KJ |
K {ar {a2} (as cy >

Question 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

oO Data link layer addresses are logical and network layer addresses are physical.

oO Network layer addresses are either 32 or 128 bits in length.

oO Data link layer addresses are physical and network layer addresses are logical.

oO Network layer addresses are logical and data link addresses are expressed as 12 hexadecimal digits.

oO Data link layer addresses are 32 bits in length.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 58
<!-- 2026-11-25 21:15:39 -->

oe eee EA NN Ie. eng IN “C5
€ lari Jaz| jas >
Question 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)
0 Data link layer addresses are logical and network layer addresses are physical.
0 Network layer addresses are either 32 or 128 bits in length.
0 Data link layer addresses are physical and network layer addresses are logical.
0 Network layer addresses are logical and data link addresses are expressed as 12 hexadecimal digits.
0 Data link layer addresses are 32 bits in length.
0 Network layer addresses are expressed as 12 hexadecimal digits and data link layer addresses are decimal.
4 of 6 Questions
Skip All Skip Question Submit


## Bagian 59
<!-- 2026-11-25 21:16:19 -->

< (an (ae) as) (os) »

Ouestion 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

0 Data link layer addresses are logical and network layer addresses are physical.

0 Data link layer addresses are physical and network layer addresses are logical.

0 Data link layer addresses are 32 bits in length.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 60
<!-- 2026-11-25 21:16:27 -->

< (an (ae) as) (os) »

Ouestion 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

0 Data link layer addresses are physical and network layer addresses are logical.

Oo Data link layer addresses are 32 bits in length.

0 Network layer addresses are expressed as 12 hexadecimal digits and data link layer addresses are decimal.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 61
<!-- 2026-11-25 21:16:33 -->

« fan) (az) {a3} fa) KI ?

Ouestion 5
What is the order of the two addresses in the data link frame?

© Destination IP source IP

© Destination MAC, source MAC

O Destination MAC, source IP

O Source MAC, destination MAC

© _ Source IP destination IP

5 of 6 Questions
Skip All, Skip Question Submit


## Bagian 62
<!-- 2026-11-25 21:16:42 -->

< fan) (az) (oo) (aa) ?

Ouestion 5
What is the order of the two addresses in the data link frame?

© Destination MAC, source MAC

O Destination MAC, source IP

O Source MAC, destination MAC

© _ Source IP destination IP

5 of 6 Questions
Skip All, Skip Question Submit


## Bagian 63
<!-- 2026-11-25 21:16:48 -->

€ {ar} (az) (as) (aa) [os] fe) >
Question 6
True or False? Data Link addresses are physical so they never change in the data link frame from source to destination.
© Fase
0D True
6 of 6 Questions
Skip All Skip Question Submit


## Bagian 64
<!-- 2026-11-25 21:17:00 -->

< (an) (az) (as) (aa) (as) (as) MERK >
Question 5
What is the order of the two addresses in the data link frame?
Destination IP, source IP
Destination MAC, source MAC
Destination MAC, source IP
Source MAC, destination MAC


## Bagian 65
<!-- 2026-11-25 21:17:07 -->

« (ar) (az) faal (ae) (as) (oo. KEREN »
Ouestion 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)
Data link layer addresses are physical and network layer addresses are logical.
Data link layer addresses are 32 bits in length.
Network layer addresses are expressed as 12 hexadecimal digits and data link layer addresses are decimal.


## Bagian 66
<!-- 2026-11-25 21:17:24 -->

‘ \ + 4 - # “ Ld
| 4 x | | ? » ‘]
| ai It | ary "8, » we — “aan
(A 1g bd ? 4 * : |
< [ar] @ >
Question 2
True or false? The right-most part of an IP address is used to identify the network that a device belongs to.
0D True
| @ False |
2 of 6 Questions


## Bagian 67
<!-- 2026-11-25 21:17:38 -->

< Jan) (ae) fa) Kg >

Question 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

0 Data link layer addresses are physical and network layer addresses are logical.

0 Data link layer addresses are 32 bits in length.

0 Network layer addresses are logical and data link addresses are expressed as 12 hexadecimal digits.

0 Data link layer addresses are logical and network layer addresses are physical.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 68
<!-- 2026-11-25 21:17:41 -->

< Jan) (ae) fa) Kg >

Question 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

0 Data link layer addresses are physical and network layer addresses are logical.

0 Data link layer addresses are 32 bits in length.

0 Data link layer addresses are logical and network layer addresses are physical.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 69
<!-- 2026-11-25 21:17:55 -->

< [ar] (az| (as) (aa) (os) IG >
Question 6
True or False? Data Link addresses are physical so they never change in the data link frame from source to destination.
O True
6 of 6 Questions
Skip All Skip Question Submit


## Bagian 70
<!-- 2026-11-25 21:17:59 -->

< 5 >
Question 6
True or False? Data Link addresses are physical so they never change in the data link frame from source to destination.
O Fase
6 of 6 Questions


## Bagian 71
<!-- 2026-11-25 21:18:13 -->

« (ar) (az) faal (ae) (as) (oo. KEREN »
Ouestion 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)
Data link layer addresses are physical and network layer addresses are logical.
Data link layer addresses are 32 bits in length.
Data link layer addresses are logical and network layer addresses are physical.


## Bagian 72
<!-- 2026-11-25 21:18:41 -->

< Jan) (ae) fa) Kg >

Question 4
Which of the following statements are true regarding network layer and data link layer addresses? (Choose three.)

0 Data link layer addresses are logical and network layer addresses are physical.

0 Network layer addresses are expressed as 12 hexadecimal digits and data link layer addresses are decimal.

0 Data link layer addresses are physical and network layer addresses are logical.

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 73
<!-- 2026-11-25 21:18:53 -->

< 5 >
Question 5
What is the order of the two addresses in the data link frame?
O _ Source MAC, destination MAC
© Destination MAC, source IP
oO Source IP, destination IP
oO Destination IP, source IP
5 of 6 Questions


## Bagian 74
<!-- 2026-11-25 21:19:11 -->

< | ResuiPage >
Question 1
True or false? Frames exchanged between devices in different IP networks must be forwarded to a default gateway.
False

