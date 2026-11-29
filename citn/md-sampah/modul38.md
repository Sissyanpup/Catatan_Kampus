
## Bagian 1
<!-- 2026-11-25 21:19:44 -->

3.8.1 What did I learn in this module?

The Rules

All communication methods have three elements in common: message source (sender), message destination (receiver), and channel.
Sending a message is governed by rules called protocols. Protocols must include: an identified sender and receiver, common language
and grammar, speed and timing of delivery, and confirmation or acknowledgment requirements. Common computer protocols include
these requirements: message encoding, formatting and encapsulation, size, timing, and delivery options. Encoding is the process of
converting information into another acceptable form, for transmission. Decoding reverses this process to interpret the information.
Message formats depend on the type of message and the channel that is used to deliver the message. Message timing includes flow
control, response timeout, and access method. Message delivery options include unicast, multicast, and broadcast.

Protocols

Protocols are implemented by end-devices and intermediary devices in software, hardware, or both. A message sent over a computer
network typically requires the use of several protocols, each one with its own functions and format. Each network protocol has its own
function, format, and rules for communications. The Ethernet family of protocols includes IP, TCP, HTTP, and many more. Protocols secure
data to provide authentication, data integrity, and data encryption: SSH, SSL, and TLS. Protocols enable routers to exchange route
information, compare path information, and then to select the best path to the destination network: OSPF and BGP. Protocols are used for
the automatic detection of devices or services: DHCP and DNS. Computers and network devices use agreed-upon protocols that provide
the following functions: addressing, reliability, flow control, sequencing, error-detection, and application interface.

Protocol Suites

A protocol suite is a group of inter-related protocols necessary to perform a communication function. A protocol stack shows how the
individual protocols within a suite are implemented. Since the 1970s there have been several different protocol suites, some developed
by a standards organization and others developed by various vendors. TCP/IP protocols are available for the application, transport, and
internet layers. TCP/IP is the protocol suite used by today’s networks and internet. TCP/IP offers two important aspects to vendors and
manufacturers: open standard protocol suite, and standards-based protocol suite. The TCP/IP protocol suite communication process
enables such processes as a web server encapsulating and sending a web page to a client. as well as the client de-encapsulating the


## Bagian 2
<!-- 2026-11-25 21:19:49 -->

MS GUSI TG MALAS PP AAA RI YAN DAP CHIE DANO. NP RD ANA PSA MAS IIS AI AA UP PIALA UG PAS
the following functions: addressing, reliability, flow control, seguencing, error-detection, and application interface.

Protocol Suites

A protocol suite is a group of inter-related protocols necessary to perform a communication function. A protocol stack shows how the
individual protocols within a suite are implemented. Since the 1970s there have been several different protocol suites, some developed
by a standards organization and others developed by various vendors. TCP/IP protocols are available for the application, transport, and
internet layers. TCP/IP is the protocol suite used by today’s networks and internet. TCP/IP offers two important aspects to vendors and
manufacturers: open standard protocol suite, and standards-based protocol suite. The TCP/IP protocol suite communication process
enables such processes as a web server encapsulating and sending a web page to a client, as well as the client de-encapsulating the
web page for display in a web browser.

Standards Organizations

Open standards encourage interoperability, competition, and innovation. Standards organizations are usually vendor-neutral, non-profit
organizations established to develop and promote the concept of open standards. Various organizations have different responsibilities for
promoting and creating standards for the internet including: ISOC, IAB, IETF, and IRTF. Standards organizations that develop and support
TCP/IP include: ICANN and IANA. Electronic and communications standards organizations include: IEEE, EIA, TIA, and ITU-T.

Reference Models

The two reference models that are used to describe network operations are OSI and TCP/IP. The OSI model has seven layers:

7 - Application

6 - Presentation

5 - Session

4 - Transport

3 - Network

2 - Data Link

1 - Physical

The TCP/IP model has four layers:

4 - Application


## Bagian 3
<!-- 2026-11-25 21:19:53 -->

eee ee REI AI EE IE TE IK TE URE DINAS BE ANSENANAN Ig. MPN, VA, Ia EE, SIKA BENE FORCE ENS UE IGE LOUIE DO IG USUI BINA OUP Ut
TCP/IP include: ICANN and IANA. Electronic and communications standards organizations include: IEEE, EIA, TIA, and ITU-T.
Reference Models
The two reference models that are used to describe network operations are OSI and TCP/IP. The OSI model has seven layers:
7 - Application
6 - Presentation
5 - Session
4 - Transport
3 - Network
2 - Data Link
1 - Physical
The TCP/IP model has four layers:
4 - Application
3 - Transport
2 - Internet
1 - Network Access
Data Encapsulation
Segmenting messages has two primary benefits:
+ By sending smaller individual pieces from source to destination, many different conversations can be interleaved on the network.
This is called multiplexing.
+ Segmentation can increase the efficiency of network communications. If part of the message fails to make it to the destination only
the missing parts need to be retransmitted.
TCP is responsible for sequencing the individual segments. The form that a piece of data takes at any layer is called a protocol data unit
(PDU). During encapsulation, each succeeding layer encapsulates the PDU that it receives from the layer above in accordance with the


## Bagian 4
<!-- 2026-11-25 21:20:00 -->

9- Transport
2 - Internet
1 - Network Access
Data Encapsulation
Segmenting messages has two primary benefits:
+ By sending smaller individual pieces from source to destination, many different conversations can be interleaved on the network.
This is called multiplexing.
+ Segmentation can increase the efficiency of network communications. If part of the message fails to make it to the destination only
the missing parts need to be retransmitted.
TCP is responsible for sequencing the individual segments. The form that a piece of data takes at any layer is called a protocol data unit
(PDU). During encapsulation, each succeeding layer encapsulates the PDU that it receives from the layer above in accordance with the
protocol being used. When sending messages on a network, the encapsulation process works from top to bottom. This process is
reversed at the receiving host and is known as de-encapsulation. De-encapsulation is the process used by a receiving device to remove
one or more of the protocol headers. The data is de-encapsulated as it moves up the stack toward the end-user application.
Data Access
The network and data link layers are responsible for delivering the data from the source device to the destination device. Protocols at
both layers contain a source and destination address, but their addresses have different purposes:
+ Network layer source and destination addresses - Responsible for delivering the IP packet from the original source to the final
destination, which may be on the same network or a remote network.
+ Data link layer source and destination addresses - Responsible for delivering the data link frame from one network interface card
(NIC) to another NIC on the same network.
The IP addresses indicate the original source IP address and final destination IP address. An IP address contains two parts: the network
portion (IPv4) or Prefix (IPv6) and the host portion (IPv4) or Interface ID (IPv6). When the sender and receiver of the IP packet are on the
same network, the data link frame is sent directly to the receiving device. On an Ethernet network, the data link addresses are known as
Ethernet Media Access Control (MAC) addresses. When the sender of the packet is on a different network from the receiver, the source
and destination IP addresses will represent hosts on different networks. The Ethernet frame must be sent to another device known as the
router or default gateway.


## Bagian 5
<!-- 2026-11-25 21:20:04 -->

reversed at the receiving host and is known as de-encapsulation. De-encapsulation is the process used by a receiving device to remove
one or more of the protocol headers. The data is de-encapsulated as it moves up the stack toward the end-user application.
Data Access
The network and data link layers are responsible for delivering the data from the source device to the destination device. Protocols at
both layers contain a source and destination address, but their addresses have different purposes:
+ Network layer source and destination addresses - Responsible for delivering the IP packet from the original source to the final
destination, which may be on the same network or a remote network.
+ Data link layer source and destination addresses - Responsible for delivering the data link frame from one network interface card
(NIC) to another NIC on the same network.
The IP addresses indicate the original source IP address and final destination IP address. An IP address contains two parts: the network
portion (IPv4) or Prefix (IPv6) and the host portion (IPv4) or Interface ID (IPv6). When the sender and receiver of the IP packet are on the
same network, the data link frame is sent directly to the receiving device. On an Ethernet network, the data link addresses are known as
Ethernet Media Access Control (MAC) addresses. When the sender of the packet is on a different network from the receiver, the source
and destination IP addresses will represent hosts on different networks. The Ethernet frame must be sent to another device known as the
router or default gateway.
{ | & “ Te 1 =
| \ ' “gg > nd ° ! omy:
Jae : : 1
| ¢ | ” 1 “ 1 v 4
| ( | 1 \ a - ega, ..
1 qt -
| “ | a - 1 a
J ; » vr ft Ng = ee _— » . 4 1
= ~ al ~ = ~ a
| 1 ‘ ~ =. “See Is " |
| Cl tom “ 1. —kd > » . 4 - ‘ ;
. - “ - N
(re 1 N © 18 Sy, a | 7 4 . 1
> . : : .
RN . A 3


## Bagian 6
<!-- 2026-11-25 21:20:15 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
< >
Question 1
Which three acronyms/initialisms represent standards organizations? (Choose three.)
DO os
OF
O mac
O  tcpsp
O siIEEE
1 of 15 Questions
Skip All Skip Question Submit


## Bagian 7
<!-- 2026-11-25 21:20:26 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
< [a] B >
Question 2
What type of communication will send a message to all devices on a local area network?
O _ Unicast
© _ Broadcast
©  Alicast
©  Multicast
2 of 15 Questions
Skip All Skip Question Submit


## Bagian 8
<!-- 2026-11-25 21:20:33 -->

0. eC) Men uUaIT hdr ee j4. LL ———
NN @ >
Question 3
In computer communication, what is the purpose of message encoding?
O To interpret information
O To convert information to the appropriate form for transmission
O To negotiate correct timing for successful communication
O To break large messages into smaller frames
3 of 15 Questions
Skip All Skip Question Submit


## Bagian 9
<!-- 2026-11-25 21:20:41 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jar} {a2} jas >
Question 4
Which message delivery option is used when all devices need to receive the same message simultaneously?
© _ Broadcast
©O © Unicast
© _ Multicast
O Duplex
4 of 15 Questions
Skip All Skip Question Submit


## Bagian 10
<!-- 2026-11-25 21:20:51 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ Jar} {az} Jas} Jaa (3 >
Question 5
What are two benefits of using a layered network model? (Choose two.)
0 It ensures a device at one layer can function at the next higher layer.
0 It prevents designers from creating their own model.
0 It speeds up packet delivery.
0 It assists in protocol design.
0 It prevents technology in one layer from affecting other layers.
5 of 15 Questions
Skip All Skip Question Submit


## Bagian 11
<!-- 2026-11-25 21:21:19 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ {ar} (az) (as) (aa) {os} (Bl >
Question 6
What is the purpose of protocols in data communications?
O Specifying the bandwidth of the channel or medium for each type of communication
O Specifying the device operating systems that will support the communication
O Dictating the content of the message sent during communication
O Providing the rules required for a specific type of communication to occur
6 of 15 Questions
Skip All Skip Question Submit


## Bagian 12
<!-- 2026-11-25 21:21:37 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ (ar) {a2| {a3} (aa) (as) (ae) [i >
Question 7
Which logical address is used for delivery of data to a remote network?
© Destination port number
© _ Source IP address
© Source MAC address
© __ Destination MAC address
© Destination IP address
7 of 15 Questions
Skip All Skip Question Submit


## Bagian 13
<!-- 2026-11-25 21:22:24 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ {ar {a2| {a3} (aa) (as) (ae) fa) KI >
Question 8
What is the general term that is used to describe a piece of data at any layer of a networking model?
© Protocol data unit
O Segment
© Frame
© Packet
8 of 15 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-11-25 21:22:48 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ [a1] (ae) [3] (ae) (os) (ee) er) >
Question 8
What is the general term that is used to describe a piece of data at any layer of a networking model?
©O Frame
© Packet
8 of 15 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-11-25 21:22:54 -->

Ba CO Ee ee ee ko ee I‘, HF
€ (ar) {a2| {a3} {as} [as] {as} (aa) {as} (BB) >
Question 9
Which two protocols function at the internet layer? (Choose two.)
OO ppp
DO 800rp
oO pep
O pop
OO icmp
9 of 15 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-11-25 21:23:04 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jar) {a2| {a3} (aa) (as) (as) [a7] (as) (oo) BB >
Question 10
Which layer of the OSI model defines services to segment and reassemble data for individual communications between end devices?
O _ Network
© Presentation
O Transport
O Application
O session
10 of 15 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-11-25 21:23:30 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jar) {a2| {a3} {as} (as) {a6} (aa) {as} {ae} far) Bi >
Question 11
Which type of communication will send a message to a group of host destinations simultaneously?
O  anycast
© _ Broadcast
© Multicast
©O | Unicast
11 of 15 Questions
Skip All Skip Question Submit


## Bagian 18
<!-- 2026-11-25 21:23:42 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ {ar| {a2| {a3} {as} (as) (as) [a7] (as) {a2} lan [arn] iB >
Question 12
What process is used to receive transmitted data and convert it into a readable message?
© _ Encapsulation
© Access control
© Flow control
O Decoding
12 of 15 Questions
Skip All Skip Question Submit


## Bagian 19
<!-- 2026-11-25 21:23:56 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jar} {a2} fas} aa} fas} Jas! faz} jas} jag} laid jan ad SB >
Question 13
What is done to an IP packet before it is transmitted over the physical medium?
O It is encapsulated into a TCP segment.
O It is encapsulated in a Layer 2 frame.
O It is segmented into smaller individual pieces.
O It is tagged with information guaranteeing reliable delivery.
13 of 15 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-11-25 21:24:16 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ lari a2} jas) Jaal |as| jas) jaz} jas} jae} jaro aril farz ais au >
Question 14
What process is used to place one message inside another message for transfer from the source to the destination?
© _ Encapsulation
© Flow control
© _ Access control
© _ Decoding
14 of 15 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-11-25 21:24:29 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ Jar} {a2} fas} {aa} fas} {a6} Jari jas) jag} aro) Jamil Jar2 lara] (ara ais >
Question 15
A web client is sending a request for a webpage to a web server. From the perspective of the client, what is the correct order of the
protocol stack that is used to prepare the request for transmission?
O HTTP, TCP, IP, Ethernet
© Ethernet, IP TCP HTTP
© Ethernet, TCP IP, HTTP
O HTTP, IP, TCP, Ethernet
15 of 15 Questions
Skip All Skip Question Submit


## Bagian 22
<!-- 2026-11-25 21:24:40 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ an) (oa) (os) (aa) 05] (ae) (an) (as) (oo) fang far fara far} (ara AB >
Question 15
A web client is sending a request for a webpage to a web server. From the perspective of the client, what is the correct order of the
protocol stack that is used to prepare the request for transmission?
O HTTP, TCP, IP, Ethernet
| @ _ Ethernet, IP TCP, HTTP
O HTTP, IP, TCP, Ethernet
15 of 15 Questions


## Bagian 23
<!-- 2026-11-25 21:24:47 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ an) (oa) (os) (aa) 05] (ae) (an) (as) (oo) fang far fara far} (ara AB >
Question 15
A web client is sending a request for a webpage to a web server. From the perspective of the client, what is the correct order of the
protocol stack that is used to prepare the request for transmission?
O HTTP TCP. IP Ethernet
| @ Ethernet, IP TCP HTTP '
© Ethernet, TCP IP, HTTP
O HTTP IP, TCP Ethernet
15 of 15 Questions


## Bagian 24
<!-- 2026-11-25 21:25:01 -->

€ Ian) (ce) (oa) (os) (ce) (oo) (oo) (ae) (oo) rd 1) ed Rd rd rb MN >
Question 1
Which three acronyms/initialisms represent standards organizations? (Choose three.)
IANA
MAC
TCP/IP


## Bagian 25
<!-- 2026-11-25 21:25:08 -->

€ [a1 (ae) (aa) (ae) (as) [a6] ar) (as) (aa) fan fare] fan) fans) fara) (ars) PEKAN >
Question 4
Which message delivery option is used when all devices need to receive the same message simultaneously?
Broadcast
Multicast
Duplex


## Bagian 26
<!-- 2026-11-25 21:25:19 -->

€ Ian) (ce) (oa) (os) (ce) (oo) Co) (ae) (oo) rd G1) 4 Rd rd 3 MN »
Ouestion 5
What are two benefits of using a layered network model? (Choose two.)
It prevents designers from creating their own model.
It speeds up packet delivery.
It prevents technology in one layer from affecting other layers.


## Bagian 27
<!-- 2026-11-25 21:25:45 -->

0. eC) Men uUaIT hdr ee j4. LL ———
<8 >
Question 1
Which three acronyms/initialisms represent standards organizations? (Choose three.)
O mac
O os
O tcpyip
1 of 15 Questions
Skip All Skip Question Submit


## Bagian 28
<!-- 2026-11-25 21:26:02 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jar} {a2} jas >
Question 4
Which message delivery option is used when all devices need to receive the same message simultaneously?
©O © Unicast
© _ Broadcast
© _ Multicast
O Duplex
4 of 15 Questions
Skip All Skip Question Submit


## Bagian 29
<!-- 2026-11-25 21:26:13 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
< (a) (ce) (es) >
Question 2
What type of communication will send a message to all devices on a local area network?
| @ Broadcast |
©O © Unicast
© _ Multicast
©  Alicast
2 of 15 Questions
Skip All Skip Question Submit


## Bagian 30
<!-- 2026-11-25 21:26:28 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
< ar) (ae) (oa) @ >
Question 4
Which message delivery option is used when all devices need to receive the same message simultaneously?
©O © Unicast
© _ Broadcast
© _ Multicast
| © Duplex |
4 of 15 Questions
Skip All Skip Question Submit


## Bagian 31
<!-- 2026-11-25 21:26:57 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ [ar] (az) [a3] (as) (os) >
Question 6
What is the purpose of protocols in data communications?
| O Specifying the device operating systems that will support the communication |
O Specifying the bandwidth of the channel or medium for each type of communication
O Dictating the content of the message sent during communication
O Providing the rules required for a specific type of communication to occur
6 of 15 Questions
Skip All Skip Question Submit


## Bagian 32
<!-- 2026-11-25 21:27:05 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
« [ar] (az) [a3] (aa) (as) (oo GE >
Question 7
Which logical address is used for delivery of data to a remote network?
© _ Source IP address
© Destination IP address
| (0 Destination MAC address |
O Destination port number
© _ Source MAC address
7 of 15 Questions
Skip All Skip Question Submit


## Bagian 33
<!-- 2026-11-25 21:27:17 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ Jan) [a2] (as) (aa [as] (ae) (ar) (Gg >
Question 8
What is the general term that is used to describe a piece of data at any layer of a networking model?
| O segment |
© Protocol data unit
© Packet
© Frame
8 of 15 Questions
Skip All Skip Question Submit


## Bagian 34
<!-- 2026-11-25 21:27:24 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ [a1 (az (as| (aa (as| (as (ar [a8] (as ig >
Question 10
Which layer of the OSI model defines services to segment and reassemble data for individual communications between end devices?
O session
| © Application |
© _ Network
O Transport
© Presentation
10 of 15 Questions
Skip All Skip Question Submit


## Bagian 35
<!-- 2026-11-25 21:27:37 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
€ lari a2} jas) Jaal |as| jas) jaz} jas} jae} jaro aril farz ais au >
Question 14
What process is used to place one message inside another message for transfer from the source to the destination?
© _ Decoding
© Access control
© _ Encapsulation
© Flow control
14 of 15 Questions
Skip All Skip Question Submit


## Bagian 36
<!-- 2026-11-25 21:27:48 -->

0. eC) Men uUaIT hdr ee j4. LL ———
€ an) (oa) (os) (aa) 05] (ae) (an) (as) (oo) fang far fara far} (ara AB >
Question 15
A web client is sending a request for a webpage to a web server. From the perspective of the client, what is the correct order of the
protocol stack that is used to prepare the request for transmission?
O Ethernet, IP TCP, HTTP
| @ HTTP. IP. TCP Ethernet
O HTTP TCP, IP, Ethernet
© Ethernet, TCP, IP HTTP
15 of 15 Questions


## Bagian 37
<!-- 2026-11-25 21:27:52 -->

00 BER oo SI Ii: dea hun SU -.. — Sa j7. --—.. EEE
< [ar] (aa) (aa) (aa) or) (ae) (ar) (ae) (oo) fang (ar (ar far (ave) ars MEA »
(
You have scored 73%.
Congratulations, you have passed the exam.
Review Assessment


## Bagian 38
<!-- 2026-11-25 21:28:17 -->

0. eC) Men uUaIT hdr ee j4. LL ———
< [a1] (ae) [a3] (as (os) (as) (ar) (as) (an) (ena) (ani) fana fans) (ana) (ons ERA >
Question 15
A web client is sending a request for a webpage to a web server. From the perspective of the client, what is the correct order of the
protocol stack that is used to prepare the request for transmission?
Ethernet, IP TCP HTTP
| x HTTP, IP, TCP, Ethernet |
HTTP TCP, IP Ethernet
Ethernet, TCP, IP HTTP

