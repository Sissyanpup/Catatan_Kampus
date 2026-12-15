
## Bagian 1
<!-- 2026-12-13 18:48:47 -->

=< 9.4.1 What did | learn in this module? CA BN @®
9.4.1 What did I learn in this module?
MAC and IP
Layer 2 physical addresses (i.e., Ethernet MAC addresses) are used to deliver the data link frame with the encapsulated IP packet from
one NIC to another NIC on the same network. If the destination IP address is on the same network, the destination MAC address will be
that of the destination device. When the destination IP address (IPv4 or IPv6) is on a remote network, the destination MAC address will be
the address of the host default gateway (i.e., the router interface). Along each link in a path, an IP packet is encapsulated in a frame. The
frame is specific to the data link technology associated that is associated with that link, such as Ethernet. If the next-hop device is the
final destination, the destination MAC address will be that of the device Ethernet NIC. How are the IP addresses of the IP packets in a
data flow associated with the MAC addresses on each link along the path to the destination? For IPv4 packets, this is done through a
process called ARP. For IPv6 packets, the process is ICMPv6 ND.
ARP
Every IP device on an Ethernet network has a unique Ethernet MAC address. When a device sends an Ethernet Layer 2 frame, it contains
these two addresses: destination MAC address and source MAC address. A device uses ARP to determine the destination MAC address
of a local device when it knows its IPv4 address. ARP provides two basic functions: resolving IPv4 addresses to MAC addresses and
maintaining a table of IPv4 to MAC address mappings. The ARP request is encapsulated in an Ethernet frame using this header
information: source and destination MAC addresses and type. Only one device on the LAN will have an IPv4 address that matches the
target IPv4 address in the ARP request. All other devices will not reply. The ARP reply contains the same header fields as the request.
Only the device that originally sent the ARP request will receive the unicast ARP reply. After the ARP reply is received, the device will add
the IPv4 address and the corresponding MAC address to its ARP table. When the destination IPv4 address is not on the same network as
the source IPv4 address, the source device needs to send the frame to its default gateway. This is the interface of the local router. For
each device, an ARP cache timer removes ARP entries that have not been used for a specified period of time. Commands may also be
used to manually remove some or all of the entries in the ARP table. As a broadcast frame, an ARP request is received and processed by
every device on the local network, which could cause the network to slow down. A threat actor can use ARP spoofing to perform an ARP
poisoning attack.


## Bagian 2
<!-- 2026-12-13 18:48:51 -->

=< 9.4.1 What did | learn in this module? CA SW |/@
Trame Is specinc to Ine aata IinK tecnnology associatea tnat Is associatea Witn tnat link, SUCN as Etnernet. IT tne next-nop aevice Is ne
final destination, the destination MAC address will be that of the device Ethernet NIC. How are the IP addresses of the IP packets in a
data flow associated with the MAC addresses on each link along the path to the destination? For IPv4 packets, this is done through a
process called ARP. For IPv6 packets, the process is ICMPv6 ND.
ARP
Every IP device on an Ethernet network has a unique Ethernet MAC address. When a device sends an Ethernet Layer 2 frame, it contains
these two addresses: destination MAC address and source MAC address. A device uses ARP to determine the destination MAC address
of a local device when it knows its IPv4 address. ARP provides two basic functions: resolving IPv4 addresses to MAC addresses and
maintaining a table of IPv4 to MAC address mappings. The ARP request is encapsulated in an Ethernet frame using this header
information: source and destination MAC addresses and type. Only one device on the LAN will have an IPv4 address that matches the
target IPv4 address in the ARP request. All other devices will not reply. The ARP reply contains the same header fields as the request.
Only the device that originally sent the ARP request will receive the unicast ARP reply. After the ARP reply is received, the device will add
the IPv4 address and the corresponding MAC address to its ARP table. When the destination IPv4 address is not on the same network as
the source IPv4 address, the source device needs to send the frame to its default gateway. This is the interface of the local router. For
each device, an ARP cache timer removes ARP entries that have not been used for a specified period of time. Commands may also be
used to manually remove some or all of the entries in the ARP table. As a broadcast frame, an ARP request is received and processed by
every device on the local network, which could cause the network to slow down. A threat actor can use ARP spoofing to perform an ARP
poisoning attack.
Neighbor Discovery
IPv6 does not use ARP it uses the ND protocol to resolve MAC addresses. ND provides address resolution, router discovery, and
redirection services for IPv6 using ICMPv6. ICMPv6 ND uses five ICMPv6 messages to perform these services: neighbor solicitation,
neighbor advertisement, router solicitation, router advertisement, and redirect. Much like ARP for IPv4, IPv6 devices use IPv6 ND to
resolve the MAC address of a device to a known IPv6 address.
| = . , = — S " i ;
> » | “3
dia


## Bagian 3
<!-- 2026-12-13 18:48:56 -->

=< 9.4.2 Module Quiz - Address Resolution e& OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
<@ >

Question 1
Which router component holds the routing table, ARP cache, and running configuration file?

0D ROM

© | Flash

OQ  NVRAM

O- RAM

1 of 14 Questions
Skip All Skip Question Submit


## Bagian 4
<!-- 2026-12-13 18:49:00 -->

=< 9.4.2 Module Quiz - Address Resolution e& OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
< [ar] B >

Question 2
What type of information is contained in an ARP table?

O IPv4 address to MAC address mappings

O Routes to reach destination networks

O Switch ports associated with destination MAC addresses

O Domain name to IPv4 address mappings

2 of 14 Questions
Skip All Skip Question Submit


## Bagian 5
<!-- 2026-12-13 18:49:10 -->

=< 9.4.2 Module Quiz - Address Resolution CA SW |/@
.. S1 IM TH MEI sang, aw eS, www
< {ai} [ee] >
Question 3
APC is configured to obtain an IPv4 address automatically from network 192.168.1.0/24. The network administrator issues the arp -a
command and notices an entry of 192.168.1.255 ff-ff-ff-ff-ff-ff. Which statement describes this entry?
O This entry maps to the default gateway.
O This is a dynamic map entry.
O This entry refers to the PC itself.
© __Thisis a static map entry.
3 of 14 Questions
Skip All Skip Question Submit


## Bagian 6
<!-- 2026-12-13 18:49:21 -->

=< 9.4.2 Module Quiz - Address Resolution @ A| &en ® ~
_. S1 EL MEI sang, aw eS, CO ee
€ Jar} {a2} jas laa! >
Question 4
A cybersecurity analyst believes an attacker is spoofing the MAC address of the default gateway to perform a man-in-the-middle attack.
Which command should the analyst use to view the MAC address a host is using to reach the default gateway?
© netstat -r
O route print
O ipconfig /all
O arp-a
4 of 14 Questions
Skip All Skip Question Submit


## Bagian 7
<!-- 2026-12-13 18:49:30 -->

=< 9.4.2 Module Quiz - Address Resolution e& OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
€ Jar} {a2} Jas} Jaa (3 >
Question 5
What will a Layer 2 switch do when the destination MAC address of a received frame is not in the MAC table?
© _itinitiates an ARP request.
O It notifies the sending host that the frame cannot be delivered.
O It forwards the frame out of all ports except for the port at which the frame was received.
O It broadcasts the frame out of all ports on the switch.
5 of 14 Questions
Skip All Skip Question Submit


## Bagian 8
<!-- 2026-12-13 18:49:43 -->

=< 9.4.2 Module Quiz - Address Resolution e& OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
€ {ar} (oz) (as) (aa) (os) >

Question 6
Which two ICMPv6 messages are used during the Ethernet MAC address resolution process? (Choose two.)
| 0 ___ Neighbor advertisement |

0 Echo request

MO Router advertisement

0 ___ Neighbor solicitation

OO Router solicitation

6 of 14 Questions
Skip All Skip Question Submit


## Bagian 9
<!-- 2026-12-13 18:49:48 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
EL CO MEST 2s. SS! Oe, aw OO eee
€ [ar] (ae) {aa} [aa] (as) (os) [E >
Question 7
How does the ARP process use an IPv4 address?
O To determine the MAC address of the remote destination host
O To determine the amount of time a packet takes when traveling from source to destination
O To determine the MAC address of a device on the same network
O To determine the network number based on the number of bits in the IPv4 address
7 of 14 Questions
Skip All Skip Question Submit


## Bagian 10
<!-- 2026-12-13 18:49:57 -->

=< 9.4.2 Module Quiz - Address Resolution & OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
« Jan) (az) [as] [ae] (os) (oo) »

Question 7
How does the ARP process use an IPv4 address?

O To determine the MAC address of the remote destination host

O To determine the amount of time a packet takes when traveling from source to destination

O To determine the MAC address of a device on the same network
| O To determine the network number based on the number of bits in the IPv4 address |

7 of 14 Questions
Skip All Skip Question Submit


## Bagian 11
<!-- 2026-12-13 18:50:04 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
_. S1 EL MEI sang, aw eS, CO ee
€ [ar] (ae) {aa} [as] (as) (as) far) (Be >

Question 8
What is one function of the ARP protocol?

O Mapping a domain name to its IP address

O Resolving an IPv4 address to a MAC address

O Maintaining a table of domain names with their resolved IP addresses

O Obtaining an IPv4 address automatically

8 of 14 Questions
Skip All Skip Question Submit


## Bagian 12
<!-- 2026-12-13 18:50:10 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
_. S1 EL MEI sang, aw eS, CO ee
€ [ar] (ae) {as} [aa] (as) (as) (az) {as} (BB) >

Question 9
Which action is taken by a Layer 2 switch when it receives a Layer 2 broadcast frame?

O It sends the frame to all ports.

O It sends the frame to all ports except the port on which it received the frame.

O It sends the frame to all ports that are registered to forward broadcasts.

© __itdrops the frame.

9 of 14 Questions
Skip All Skip Question Submit


## Bagian 13
<!-- 2026-12-13 18:50:20 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
EL CO MEST 2s. SS! Oe, aw OO eee
€ [ar] (ae) {as} [aa] (as) (ae) (az) (os) [ao] Sie >

Question 10
What addresses are mapped by ARP?

O Destination IPv4 address to the source MAC address

O Destination MAC address to the source IPv4 address

O Destination IPv4 address to the destination host name

O IPv4 address to a destination MAC address

10 of 14 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-12-13 18:50:27 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
_. S1 EL MEI sang, aw eS, CO ee
€ Jar} {a2} Jas} Jaa as} (ae) (az) (as) (as) [aro BM >

Question 11
When an IPv4 packet is sent to a host on a remote network, what information is provided by ARP?

O The MAC address of the router interface closest to the sending host

O The IPv4 address of the default gateway

O The MAC address of the switch port that connects to the sending host

O The IPv4 address of the destination host

11 of 14 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-13 18:50:32 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
_. S1 EL MEI sang, aw eS, CO ee
€ Jar} {a2} as} Jaal jas} Jas! jaz} Jas! jas and far] fag >

Question 12
The ARP table in a switch maps which two types of address together?

O Layer 3 address to a Layer 4 address

O Layer 3 address to a Layer 2 address

O Layer 4 address to a Layer 2 address

O Layer 2 address to a Layer 4 address

12 of 14 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-13 18:50:38 -->

=< 9.4.2 Module Quiz - Address Resolution CA BN @® 7
_. S1 EL MEI sang, aw eS, CO ee
€ larl jaz} jas} jaa} jas} fas} jaz} jas} jae} jaio far} jar ais >

Question 13
What is the purpose of ARP in an IPv4 network?

O To build the MAC address table in a switch from the information that is gathered

O To forward data onward based on the destination IP address

O To forward data onward based on the destination MAC address.

O To obtain a specific MAC address when an IP address is known

13 of 14 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-12-13 18:50:43 -->

=< 9.4.2 Module Quiz - Address Resolution e& OI ne 2
_. S1 EL MEI sang, aw eS, CO ee
€ larl jaz} jas} jaa} |as| fas) faz} jas} jae} jaro far} jar ais lara >

Question 14
Which destination address is used in an ARP request frame?

O 127001

O 255.255.255.255

©  o1-00-5e-00-AA-23

© | FFFFFFFF.FFFF

O 000.0

14 of 14 Questions
Skip All Skip Question Submit


## Bagian 18
<!-- 2026-12-13 18:50:50 -->

=< 9.4.2 Module Quiz - Address Resolution CA SW |/@

.. S1 IM TH MEI sang, aw eS, www
< {ar} fe) en) [0] [os] ae) [a7] (ae) [09] ng fon] ard for (ore) MAA >

( 29%

You have scored 29%.
You have not passed the exam.
Select Reset to retake the exam. Remember that you can return to the module for reference or to retake the exam at any time.
Review Assessment

