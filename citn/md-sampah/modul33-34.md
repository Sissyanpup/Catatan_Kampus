
## Bagian 1
<!-- 2026-11-25 19:48:11 -->

-.
Din : =>.
3.3.1 Network Protocol Suites
In many cases, protocols must be able to work with other protocols so that your online experience gives you everything you need for
network communications. Protocol suites are designed to work with each other seamlessly.
A protocol suite is a group of inter-related protocols necessary to perform a communication function.
One of the best ways to visualize how the protocols within a suite interact is to view the interaction as a stack. A protocol stack shows
how the individual protocols within a suite are implemented. The protocols are viewed in terms of layers, with each higher-level service
depending on the functionality defined by the protocols shown in the lower levels. The lower layers of the stack are concerned with
moving data over the network and providing services to the upper layers, which are focused on the content of the message being sent.
As illustrated in the figure, we can use layers to describe the activity occurring in face-to-face communication. At the bottom is the
physical layer where we have two people with voices saying words out loud. In the middle is the rules layer that stipulates the
requirements of communication including that a common language must be chosen. At the top is the content layer and this is where the
content of the communication is actually spoken.
NX


## Bagian 2
<!-- 2026-11-25 19:48:25 -->

requirements of communication including that a common language must be chosen. At the top is the content layer and this is where the
content of the communication is actually spoken.
Where i ?
Content Layer | EEE
Conversation protocol suite
1. Use a common language
2. Wait your turn Rules Layer |
3. Signal when finished
f —— Physical Layer ®
Protocol suites are sets of rules that work together to help solve a problem.


## Bagian 3
<!-- 2026-11-25 19:48:30 -->

3.3.2 Evolution of Protocol Suites
A protocol suite is a set of protocols that work together to provide comprehensive network communication services. Since the 1970s
there have been several different protocol suites, some developed by a standards organization and others developed by various vendors.
During the evolution of network communications and the internet there were several competing protocol suites, as shown in the figure.
TRAP Layer TCP/IP ISO AppleTalk oo,
HTTP ACSE
—_— DNS ROSE
Application DHCP TRSE AFP
FIP SESE
|
TPO TP1
TCP TP2 ATP AEP
inne 7 _
|
IPv4 IPV6 CONP/CMNS
Internet ICMPv4 IPX
ICMPv6 CLNP/CLNS
Network Access Ethernet ARP WLAN


## Bagian 4
<!-- 2026-11-25 19:48:39 -->

NAN 1 "Ts KATA
HTTP ACSE
eo ROSE
lication DNS AFP
App DHCP TRSE
FTP SESE
TPO TP1
TCP ATP AEP
Transport TP2
po UDP TP3 TP4 NBP RTMP SPX
Ka CONP/CMNS IPX
Internet CLNP/CLNS
ICMPv6
Network Access Ethernet ARP WLAN

« Internet Protocol Suite or TCP/IP - This is the most common and relevant protocol suite used today. The TCP/IP protocol suite is an open standard protocol
suite maintained by the Internet Engineering Task Force (IETF).

+ Open Systems Interconnection (OSI) protocols - This is a family of protocols developed jointly in 1977 by the International Organization for Standardization
(ISO) and the International Telecommunications Union (ITU). The OSI protocol also included a seven-layer model called the OSI reference model. The OS!
reference model categorizes the functions of its protocols. Today OS! is mainly known for its layered model. The OS! protocols have largely been replaced by
TCP/IP

« AppleTalk - A short-lived proprietary protocol suite released by Apple Inc. in 1985 for Apple devices. In 1995, Apple adopted TCP/IP to replace AppleTalk.

« Novell NetWare - A short-lived proprietary protocol suite and network operating system developed by Novell Inc. in 1983 using the IPX network protocol. In
1995, Novell adopted TCP/IP to replace IPX.


## Bagian 5
<!-- 2026-11-25 19:48:52 -->

3.3.3 TCP/IP Protocol Example
TCP/IP protocols are available for the application, transport, and internet layers. There are no TCP/IP protocols in the network access
layer. The most common network access layer LAN protocols are Ethernet and WLAN (wireless LAN) protocols. Network access layer
protocols are responsible for delivering the IP packet over the physical medium.
The figure shows an example of the three TCP/IP protocols used to send packets between the web browser of a host and the web
server. HTTP, TCP, and IP are the TCP/IP protocols used. At the network access layer, Ethernet is used in the example. However, this
could also be a wireless standard such as WLAN or cellular service.
Web
Server Layer Name Protocol Stack
sea
sa
ada
| en “ pate
Cm


## Bagian 6
<!-- 2026-11-25 19:49:11 -->

could also be a wireless standard such as WLAN or cellular service.
Web
Server Layer Name Protocol Stack
Application Hypertext Transfer Protocol (HTTP)
Transport Transmission Control Protocol (TCP)
Internet Internet Protocol (IP)
en “ pate
Cm)
&
. _ +
7 4 , Li (3 - f
( N ,
TN -


## Bagian 7
<!-- 2026-11-25 19:49:15 -->

3.3.4 TCP/IP Protocol Suite
Today, the TCP/IP protocol suite includes many protocols and continues to evolve to support new services. Some of the more popular
ones are shown in the figure.
ICP/IP Layers
Name Host Email File Web and
System Config Transfer Web Service
DHCPv4 SMTP
Application Layer
DHCPv6 POP3
SLAAC IMAP
Connection-Oriented onnectionless TCP/IP Protocols
Transport Layer
TCP UDP
internet Protoco Messaging Routing Protocols |
Internet Layer IPv4 ICMPv4 | OSPF}
_ NAT ICMPV6 as)


## Bagian 8
<!-- 2026-11-25 19:49:24 -->

ICP/IP Layers
Name Host Email File Web and
System Config Transfer Web Service
DHCPv4 SMTP
Application Layer
DHCPv6 POP3
SLAAC IMAP
onnection-Oriented onnectionless TCP/IP Protocols
Transport Layer
TCP UDP
internet Protoco! Messaging Routing Protocols |
Internet Layer IPv4 Ta ICMPv4 | OSPF}
IGMPE a)
P6 «2
ICMPv6 ND
Address Resolution Data Link Protocols
Network Access
a Ga | S3 Ci)
TCP/IP is the protocol suite used by the internet and the networks of today. TCP/IP has two important aspects for vendors and manufacturers:
+ Open standard protocol suite - This means it is freely available to the public and can be used by any vendor on their hardware or in their software.
« Standards-based protocol suite - This means it has been endorsed by the networking industry and approved by a standards organization. This ensures that


## Bagian 9
<!-- 2026-11-25 19:49:32 -->

Internet Layer IPv4 Ta ICMPv4 | OSPF |
TMP a)
P6 «2
ICMPv6 ND
Address Resolution Data Link Protocols
Network Access
a Ga | S3 ——
TCP/IP is the protocol suite used by the internet and the networks of today. TCP/IP has two important aspects for vendors and manufacturers:
+ Open standard protocol suite - This means it is freely available to the public and can be used by any vendor on their hardware or in their software.
« Standards-based protocol suite - This means it has been endorsed by the networking industry and approved by a standards organization. This ensures that
products from different manufacturers can interoperate successfully.
Click each button for a brief description of protocols at each layer.
Application Layer Transport layer Internet Layer Network Access Layer
Application Layer
Name System
- DNS - Domain Name System. Translates domain names such as cisco.com, into IP addresses.
Host Config
- DHCPv4 - Dynamic Host Configuration Protocol for IPv4. A DHCPv4 server dynamically assigns IPv4 addressing information to


## Bagian 10
<!-- 2026-11-25 19:49:40 -->

Click each button for a brief description of protocols at each layer.
Application Layer Transport layer Internet Layer Network Access Layer
Application Layer
Name System
« DNS - Domain Name System. Translates domain names such as cisco.com, into IP addresses.
Host Config
+ DHCPv4 - Dynamic Host Configuration Protocol for IPv4. A DHCPv4 server dynamically assigns IPv4 addressing information to
DHCPv4 clients at start-up and allows the addresses to be re-used when no longer needed.
« DHCPv6 - Dynamic Host Configuration Protocol for IPv6. DHCPv6 is similar to DHCPv4. A DHCPV6 server dynamically assigns
IPv6 addressing information to DHCPV6 clients at start-up.
« SLAAC - Stateless Address Autoconfiguration. A method that allows a device to obtain its IPv6 addressing information without
using a DHCPV6 server.
Email
«+ SMTP - Simple Mail Transfer Protocol. Enables clients to send email to a mail server and enables servers to send email to other
servers.
+ POP3 - Post Office Protocol version 3. Enables clients to retrieve email from a mail server and download the email to the
client's local mail application.
+ IMAP - Internet Message Access Protocol. Enables clients to access email stored on a mail server as well as maintaining email
on the server.
File Transfer
+ FTP - File Transfer Protocol. Sets the rules that enable a user on one host to access and transfer files to and from another host
over a network. FTP is a reliable, connection-oriented, and acknowledged file delivery protocol.
+ SFTP - SSH File Transfer Protocol. As an extension to Secure Shell (SSH) protocol, SFTP can be used to establish a secure file


## Bagian 11
<!-- 2026-11-25 19:49:44 -->

DHCPv4 clients at start-up and allows the addresses to be re-used when no longer needed.

« DHCPv6 - Dynamic Host Configuration Protocol for IPv6. DHCPv6 is similar to DHCPv4. A DHCPV6 server dynamically assigns
IPv6 addressing information to DHCPV6 clients at start-up.

« SLAAC - Stateless Address Autoconfiguration. A method that allows a device to obtain its IPv6 addressing information without
using a DHCPV6 server.

Email

«+ SMTP - Simple Mail Transfer Protocol. Enables clients to send email to a mail server and enables servers to send email to other
servers.

+ POP3 - Post Office Protocol version 3. Enables clients to retrieve email from a mail server and download the email to the
client's local mail application.

+ IMAP - Internet Message Access Protocol. Enables clients to access email stored on a mail server as well as maintaining email
on the server.

File Transfer

+ FTP - File Transfer Protocol. Sets the rules that enable a user on one host to access and transfer files to and from another host
over a network. FTP is a reliable, connection-oriented, and acknowledged file delivery protocol.

+ SFTP - SSH File Transfer Protocol. As an extension to Secure Shell (SSH) protocol, SFTP can be used to establish a secure file
transfer session in which the file transfer is encrypted. SSH is a method for secure remote login that is typically used for
accessing the command line of a device.

+ TFTP - Trivial File Transfer Protocol. A simple, connectionless file transfer protocol with best-effort, unacknowledged file
delivery. It uses less overhead than FTP.

Web and Web Service

« HTTP - Hypertext Transfer Protocol. A set of rules for exchanging text, graphic images, sound, video, and other multimedia
files on the World Wide Web.

« HTTPS - HTTP Secure. A secure form of HTTP that encrypts the data that is exchanged over the World Wide Web.

+ REST - Representational State Transfer. A web service that uses application programming interfaces (APIs) and HTTP requests
to create web applications.


## Bagian 12
<!-- 2026-11-25 19:49:49 -->

- Standards-based protocol suite - This means it has been endorsed by the networking industry and approved by a standards organization. This ensures that
products from different manufscturers can interoperate successfully.
Click each button for a brief description of protocols at each layer.
Application Layer Transport layer Internet Layer Network Access Layer
Transport layer
Connection-Oriented
+ TCP - Transmission Control Protocol. Enables reliable communication between processes running on separate hosts and
provides reliable, acknowledged transmissions that confirm successful delivery.
Connectionless
« UDP - User Datagram Protocol. Enables a process running on one host to send packets to a process running on another host.
However, UDP does not confirm successful datagram transmission.
- > “ S1) - ‘
1 . x _ & Bt — Ps
/ ~ oe ! oN 3 J 3
21 PF 4 ae Na” FN |
‘ + -
, “ Ld “ -
{ + ' 1 & “~ 7 i
. 2 - . ' |
| a: = / |
sn a { ®


## Bagian 13
<!-- 2026-11-25 19:49:53 -->

oh a
Application Layer Transport layer Internet Layer Network Access Layer
Internet Layer
Internet Protocol

+ IPv4 - Internet Protocol version 4. Receives message segments from the transport layer, packages messages into packets, and
addresses packets for end-to-end delivery over a network. IPv4 uses a 32-bit address.
+ IPv6 - IP version 6. Similar to IPv4 but uses a 128-bit address.
+ NAT - Network Address Translation. Translates IPv4 addresses from a private network into globally unique public IPv4
addresses.
Messaging
« ICMPv4 - Internet Control Message Protocol for IPv4. Provides feedback from a destination host to a source host about errors
in packet delivery.
+ ICMPv6 - ICMP for IPv6. Similar functionality to ICMPv4 but is used for IPv6 packets.
+ ICMPv6 ND - ICMPv6 Neighbor Discovery. Includes four protocol messages that are used for address resolution and duplicate
address detection.
Routing Protocols
+ OSPF - Open Shortest Path First. Link-state routing protocol that uses a hierarchical design based on areas. OSPF is an open
standard interior routing protocol.
+ EIGRP - EIGRP - Enhanced Interior Gateway Routing Protocol. An open standard routing protocol developed by Cisco that uses
a composite metric based on bandwidth, delay, load and reliability.
+ BGP - Border Gateway Protocol. An open standard exterior gateway routing protocol used between Internet Service Providers
(ISPs). BGP is also commonly used between ISPs and their large private clients to exchange routing information.


## Bagian 14
<!-- 2026-11-25 19:49:58 -->

oh a
Application Layer Transport layer Internet Layer Network Access Layer
Network Access Layer
Address Resolution
+ ARP - Address Resolution Protocol. Provides dynamic address mapping between an IPv4 address and a hardware address.
Note: You may see other documentation state that ARP operates at the Internet Layer (OSI Layer 3). However, in this course we
state that ARP operates at the Network Access layer (OSI Layer 2) because it's primary purpose is the discover the MAC
address of the destination. A MAC address is a Layer 2 address.
Data Link Protocols
+ Ethernet - Defines the rules for wiring and signaling standards of the network access layer.
« WLAN - Wireless Local Area Network. Defines the rules for wireless signaling across the 2.4 GHz and 5 GHz radio frequencies.
D m3
| | | \ . } ’ > ;
f r 1 AN cl - oN -
| J : L - 2 = a" “ SNS =i iti
i}, < ' "ga = a ™S NRwC, na” .
9 'A 1 4 >? “<a a |
. s * -
(7 1 , 1 © - —- ff f
| > ‘ . |
| TN . | . : .


## Bagian 15
<!-- 2026-11-25 19:50:02 -->

3.3.5 TCP/IP Communication Process
The animations in the figures demonstrate the complete communication process using an example of a web server transmitting data to a
client.
Click the Play in the figure to view an animation of a web server encapsulating and sending a web page to a client.
User Data
TCP Segment
IP Packet
Ethernet Frame
Web Server Web Client


## Bagian 16
<!-- 2026-11-25 19:50:37 -->

| cwemet Tip ice | Data “|

TCP Segment

IP Packet
Ethernet Frame

Web Server Web Client
»
0101011010100101111011010100100101010110110
ef eee ee


## Bagian 17
<!-- 2026-11-25 19:50:41 -->

Click the Play in the next figure to view an animation of the client receiving, and de-encapsulating the web page for display in the web
browser.
Enemet TAP a
TCP Segment
IP Packet
Ethernet Frame
1 2
0101011010100101111011010100100101010110110


## Bagian 18
<!-- 2026-11-25 19:51:17 -->

| EL EY BGG eee NU an sm uas
<@ >
Question 1
UDP and TCP belong to which layer of the TCP/IP protocol?
© Internet
O Application
© __ Transport
O _ Network access
1 of 6 Questions
Skip All Skip Question Submit


## Bagian 19
<!-- 2026-11-25 19:51:38 -->

< lal & >

Question 2
Which two protocols belong in the TCP/IP model application layer?

OO ONS

OO icmp

UD  DHCP

(0 ‘OSPF

OO _— EIGRP

2 of 6 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-11-25 19:51:58 -->

. BL Be © nata eee MO eee errr mw
K jail {a2 K3 >
Question 3
Which protocol operates at the network access layer of the TCP/IP model?
O Ethernet
O P
O HTTP
O DNS
3 of 6 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-11-25 19:52:04 -->

| Bb Be RCs Pe ee ee www hi
< fa) [oe] B >
Question 3
Which protocol operates at the network access layer of the TCP/IP model?
| © Ethernet N
O pep
O HTTP
© ONS
3 of 6 Questions
Skip All Skip Question SUS


## Bagian 22
<!-- 2026-11-25 19:52:08 -->

< Jan) [a2| (as) >

Question 4
Which of the following are protocols that provide feedback from the destination host to the source host regarding errors in packet
delivery? (Choose two.)

oO UDP

oO TCP

oO IPv4

oO ICMPv4

oO IPv6

4 of 6 Questions
Skip All Skip Question Submit


## Bagian 23
<!-- 2026-11-25 19:52:23 -->

€ (ar) (az) (as) aa) (GBI >

Question 5
A device receives a data link frame with data and processes and removes the Ethernet information. What information would be the next
to be processed by the receiving device?

© _ UDP at the internet layer

O HTML at the application layer

O _ TCP at the transport layer

© [Pat the internet layer

O HTTP at the application layer

5 of 6 Questions
Skip All Skip Question Submit


## Bagian 24
<!-- 2026-11-25 19:52:36 -->

€ [a1] (oz) (as) (aa) (os) BB >

Question 6
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)

CJ) Internet Protocol

CU) Messaging

CJ) Ethernet

CJ) Address Resolution

File Transfer

CJ) Routing Protocols

6 of 6 Questions
Skip All Skip Question Submit


## Bagian 25
<!-- 2026-11-25 19:52:54 -->

< a6 >

Question 6
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)

mM) Internet Protocol

0 Messaging

CJ) Ethernet

CJ Address Resolution

0 File Transfer

KJ Routing Protocols

6 of 6 Questions
Skip All Skip Question Submit


## Bagian 26
<!-- 2026-11-25 19:53:13 -->

< _ResitPoge >
Question 4
Which of the following are protocols that provide feedback from the destination host to the source host regarding errors in packet
delivery? (Choose two.)
x UDP
x TCP
IPv4
ICMPv4
IPv6
ICMPv6


## Bagian 27
<!-- 2026-11-25 19:53:29 -->

< at >

Which of the following are protocols that provide feedback from the destination host to the source host regarding errors in packet
delivery? (Choose two.)

oO ICMPv6

oO ICMPv4

oO TCP

oO UDP

mM IPv6

mM IPv4

4 of 6 Ouestions
st susanto (ISSR)


## Bagian 28
<!-- 2026-11-25 19:53:34 -->

EL BM kanan HIS, Tan eee ea
« Ja) (ae) [os] Ag >
Question 4
Which of the following are protocols that provide feedback from the destination host to the source host regarding errors in packet
delivery? (Choose two.)
oO ICMPv6
oO ICMPv4
oO TCP
oO UDP
| mn IPv6 ,
4 of 6 Ouestions


## Bagian 29
<!-- 2026-11-25 19:53:50 -->

€ an) [a2] (as) (as) (os) KE >

Question 6
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)

OO Address Resolution

0 File Transfer

CJ) Internet Protocol

OO Routing Protocols

OO Ethernet

CU) _ Messaging

6 of 6 Questions
Skip All Skip Question Submit


## Bagian 30
<!-- 2026-11-25 19:54:36 -->

< a6 >
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)
OO Ethernet
0 File Transfer
CJ Address Resolution
OO Routing Protocols
CJ) Internet Protocol
6 of 6 Questions
Skip All Skip Question Submit


## Bagian 31
<!-- 2026-11-25 19:54:46 -->

< Resta >
Question 6
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)
Ethernet
Routing Protocols
Internet Protocol


## Bagian 32
<!-- 2026-11-25 19:54:51 -->

) | ° te. Oe d |
Si f ~ - ee Ld 4 .
q CN ok ta ten ae ¢ - j £
K {ar} {a2} Jasl Jaal |as| Jas | ResultPage | >
Question 6
Which services are provided by the internet layer of the TCP/IP protocol suite? (Choose three.)
Ethernet
| x File Transfer ,
| SY Messaging ,
| x Address Resolution ,
Routing Protocols


## Bagian 33
<!-- 2026-11-25 19:55:00 -->

3.4.1 Open Standards

When buying new tires for a car, there are many manufacturers you might choose. Each of them will have at least one type of tire that fits
your car. That is because the automotive industry uses standards when they make cars. It is the same with protocols. Because there are
many different manufacturers of network components, they must all use the same standards. In networking, standards are developed by
international standards organizations.

Open standards encourage interoperability, competition, and innovation. They also guarantee that the product of no single company can
monopolize the market or have an unfair advantage over its competition.

A good example of this is when purchasing a wireless router for the home. There are many different choices available from a variety of
vendors, all of which incorporate standard protocols such as IPv4, IPv6, DHCP, SLAAC, Ethernet, and 802.11 Wireless LAN. These open
standards also allow a client running the Apple OS X operating system to download a web page from a web server running the Linux
operating system. This is because both operating systems implement the open standard protocols, such as those in the TCP/IP protocol
suite.

Standards organizations are usually vendor-neutral, non-profit organizations established to develop and promote the concept of open
standards. These organizations are important in maintaining an open internet with freely accessible specifications and protocols that can
be implemented by any vendor.

A standards organization may draft a set of rules entirely on its own or, in other cases, may select a proprietary protocol as the basis for
the standard. If a proprietary protocol is used, it usually involves the vendor who created the protocol.

The figure shows the logo for each standards organization.


## Bagian 34
<!-- 2026-11-25 19:55:18 -->

IEEE
cara "ir


## Bagian 35
<!-- 2026-11-25 19:55:21 -->

IEEE
AJ Y=
cara ' TF


## Bagian 36
<!-- 2026-11-25 19:55:25 -->

3.4.2 Internet Standards
Various organizations have different responsibilities for promoting and creating standards for the internet and TCP/IP protocol.
The figure displays standards organizations involved with the development and support of the internet.
-
Internet 3m Internet Society (ISOC)
Society Nyy
“Hp Internet Architecture Board (IAB)
1AB
« | Internet Engineering TN Internet Research
OP | Task Force (IETF) "00225 | Task Force (IRTF)
LET F ik T F
Internet Engineering Steering Group (IESG) Internet Research Steering Group (IRSG) |
OO || GM a


## Bagian 37
<!-- 2026-11-25 19:55:32 -->

-
Internet 1 Society (ISOC
Society li nternet Society (| )
“7
ns
“Hp | Internet Architecture Board (IAB)
Tr Internet Engineering KAK ON Internet Research
Task Force (IETF) Soo | Task Force (IRTF)
LET F IR T F
Internet Engineering Steering Group (IESG) Internet Research Steering Group (IRSG) |
Working Working Research Research
Group #1 Group #2 Group #1 Group #2
+ Internet Society (ISOC) - Responsible for promoting the open development and evolution of internet use throughout the world.
- Internet Architecture Board (IAB) - Responsible for the overall management and development of internet standards.
- Intenet Engineering Task Force (IETF)- Develops, updates, and maintains internet and TCP/IP technologies. This includes the process and documents for
developing new protocols and updating existing protocols, which are Known as Request for Comments (RFC) documents.
- Internet Research Task Force (IRTF)- Focused on long-term research related to internet and TCP/IP protocols such as Anti-Spam Research Group (ASRG),


## Bagian 38
<!-- 2026-11-25 19:55:36 -->

PPA HOO. UNA Ng GP LL AE ASK Ae
Task Force (IETF) Soo | Task Force (IRTF)
LET F IR T F
Internet Engineering Steering Group (IESG) Internet Research Steering Group (IRSG) |
Working Working Research Research
Group #1 Group #2 Group #1 Group #2
+ Internet Society (ISOC) - Responsible for promoting the open development and evolution of internet use throughout the world.
- Internet Architecture Board (IAB) - Responsible for the overall management and development of internet standards.
- Intenet Engineering Task Force (IETF)- Develops, updates, and maintains internet and TCP/IP technologies. This includes the process and documents for
developing new protocols and updating existing protocols, which are Known as Request for Comments (RFC) documents.
- Internet Research Task Force (IRTF)- Focused on long-term research related to internet and TCP/IP protocols such as Anti-Spam Research Group (ASRG),
Crypto Forum Research Group (CFRG), and Peer-to-Peer Research Group (P2PRG).
The next figure displays standards organizations involved with the development and support of TCP/IP and include IANA and ICANN.
aw —— —_


## Bagian 39
<!-- 2026-11-25 19:55:40 -->

The next figure displays standards organizations involved with the development and support of TCP/IP and include IANA and ICANN.
aw —— —_
ND | —
| Domain Names |

- Internet Corporation for Assigned Names and Numbers (ICANN)- Based in the United States, ICANN coordinates IP address allocation, the management of
domain names, and assignment of other information used in TCP/IP protocols.

- Internet Assigned Numbers Authority (IANA)- Responsible for overseeing and managing IP address allocation, domain name management, and protocol
identifiers for ICANN.


## Bagian 40
<!-- 2026-11-25 19:55:48 -->

3.4.3 Electronic and Communications Standards

Other standards organizations have responsibilities for promoting and creating the electronic and communication standards used to
deliver the IP packets as electronic signals over a wired or wireless medium.

These standard organizations include the following:

- Institute of Electrical and Electronics Engineers(IEEE, pronounced “I-triple-E”) - Organization of electrical engineering and
electronics dedicated to advancing technological innovation and creating standards in a wide area of industries including power and
energy, healthcare, telecommunications, and networking. Important IEEE networking standards include 802.3 Ethernet and 802.11
WLAN standard. Search the internet for other IEEE network standards.

- Electronic Industries Alliance (EIA) - Organization is best known for its standards relating to electrical wiring, connectors, and the
19-inch racks used to mount networking equipment.

+ Telecommunications Industry Association (TIA) - Organization responsible for developing communication standards in a variety of
areas including radio equipment, cellular towers, Voice over IP (VoIP) devices, satellite communications, and more.

- International Telecommunications Union-Telecommunication Standardization Sector (ITU-T) - One of the largest and oldest
communication standards organizations. The ITU-T defines standards for video compression, Internet Protocol Television (IPTV),
and broadband communications, such as a digital subscriber line (DSL).


## Bagian 41
<!-- 2026-11-25 19:56:05 -->

3.4.4 Lab - Research Networking Standards
In this lab, you will complete the following objectives:
- Part 1: Research Networking Standards Organizations
- Part 2: Reflect on Internet and Computer Networking Experience
B Research Networking Standards
1 ry 1 Pre
| 1 2 > .
| | ih) YA J BOS
| J . : = < “ “a = - a. oa
i ‘ mo - & “Sern ” .
Cla ya ~ 2 bad ee = 4 .
" K N . & “=> ~ 3
i , L - — ' , Y
l ; 2 5 Na f 3 ,


## Bagian 42
<!-- 2026-11-25 19:56:10 -->

| EL BM Kanaan AYU Tan sam vw ee
Ouestion 1
True or false. Standards organizations are usually vendor-neutral.
O Tre
O False
1 of 4 Questions
Skip All Skip Question Submit


## Bagian 43
<!-- 2026-11-25 19:56:22 -->

1 BL Me 2B RA IA Tan eee eee ee
< al & >
Question 2
This standards organization is concerned with the Request for Comments (RFC) documents that specify new protocols and update
existing ones.
O Internet Research Task Force (IRTF)
O Internet Engineering Task Force (IETF)
© Internet Society (ISOC)
O Internet Architecture Board (IAB)
2 of 4 Questions
Skip All Skip Question Submit


## Bagian 44
<!-- 2026-11-25 19:56:41 -->

1 BL Me 2B RA IA Tan eee eee ee
K fail {a 3, >
Question 3
This standards organization is responsible for IP address allocation and domain name management.
O Internet Architecture Board (IAB)
O Internet Assigned Numbers Authority (IANA)
© Internet Society (ISOC)
O Internet Engineering Task Force (IETF)
3 of 4 Questions
Skip All Skip Question Submit


## Bagian 45
<!-- 2026-11-25 19:56:51 -->

1 BL Me 2B RA IA Tan eee eee ee
K {ar {a2} (as cy >
Question 4
What types of standards are developed by the Electronics Industries Alliance (EIA)?
© _ Video compression and broadband communications
O Radio equipment and cell towers
O Electric wiring and connectors
O Voice over IP (VoIP) and satellite communications
4 of 4 Questions
Skip All Skip Question Submit


## Bagian 46
<!-- 2026-11-25 19:57:19 -->

< al & >

Question 2
This standards organization is concerned with the Request for Comments (RFC) documents that specify new protocols and update
existing ones.

O Internet Architecture Board (IAB)

O Internet Research Task Force (IRTF)

O Internet Engineering Task Force (IETF)

© Internet Society (ISOC)

2 of 4 Questions
Skip All Skip Question Submit


## Bagian 47
<!-- 2026-11-25 19:57:42 -->

. Bh BL Pt EWR ab 5 Oi EE ea ea jg... Rw
Se »
(

You have scored 75%.

Congratulations, you have passed the exam.

