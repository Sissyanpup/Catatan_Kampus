
## Bagian 1
<!-- 2026-12-15 23:58:19 -->

=< 11.10.1 Packet Tracer - Design and Implement a VLSM Addressing Scheme e Q By EN @ Pad
11.10.1 Packet Tracer - Design and Implement a VLSM
Addressing Scheme
In this lab you will design a VLSM addressing scheme given a network address and host requirements. You will configure addressing on
routers, switches, and network hosts.
« Design a VLSM IP addressing scheme given requirements.
+ Configure addressing on network devices and hosts.
« Verify IP connectivity.
+ Troubleshoot connectivity issues as required.
B Design and Implement a VLSM Addressing Scheme + Design and Implement a VLSM Addressing Scheme
SE KO Oa Na Teng : — _ —
2. ~
1 £ an / » Ra. 5 > ~ ‘er a! | % Cs \
|| 2s | : . . 1. t- . ‘ _— |
1 . $ " - SN be A
> “ aa . a
te Ta . &. = f
> ~ . ' "N
4 . 1 |


## Bagian 2
<!-- 2026-12-15 23:58:27 -->

=< 11.10.2 Lab - Design and Implement a VLSM Addressing Scheme CA! BN  @® 7
11.10.2 Lab - Design and Implement a VLSM Addressing
Scheme
Skills Practice Opportunity
You have the opportunity to practice the following skills:

« Part 1: Examine Network Requirements
+ Part 2: Design the VLSM Address Scheme
« Part 3: Cable and Configure the IPv4 Network
You can practice these skills using the Packet Tracer or lab equipment, if available.
Packet Tracer - Physical Mode (PTPM)
B Design and Implement a VLSM Addressing Scheme - 4 Design and Implement a VLSM Addressing Scheme -
Physical Mode ™ Physical Mode
Lab Equipment
B Design and Implement a VLSM Addressing Scheme


## Bagian 3
<!-- 2026-12-15 23:58:30 -->

IR ALAMI NY
Packet Tracer - Design and Implement a VLSM Addressing
Scheme
Addressing Table
Device Interface IP Address Subnet Mask Default Gateway
OC
A “—
LC
feo | | Ad
7
fsuoo [TAY
om | oo Lo 1
pfs | 1 Ah —
om | oo Lo 1
pm | 1 AI —
one oo | LK
poe aan
one oo | LK
Powe
Objectives
In this lab you will design a VLSM addressing scheme given a network address and host requirements. You
will configure addressing on routers, switches, and network hosts.
e Design a VLSM IP addressing scheme given requirements.
e Configure addressing on network devices and hosts.
e Verify IP connectivity.
e Troubleshoot connectivity issues as required.
Rackaround / Scenario


## Bagian 4
<!-- 2026-12-15 23:58:39 -->

IR ALAMI NY
Packet Tracer - Design and Implement a VLSM Addressing
Scheme - Physical Mode
Topology
G0/0/1 G0/0/0 FO/5
FO/5 BR G0/0/0 BR G0/0/1
BR1 LAN: 40 Hosts BR1-BR2 Link: 2 Hosts BR2 LAN: 25 Hosts
BR2 IoT LAN (Future): 5 Hosts
BR2 CCTV LAN (Future): 4 Hosts
BR2 HVAC C2LAN (Future): 4 Hosts
Objectives
Part 1: Examine Network Requirements
Part 2: Design the VLSM Address Scheme
Part 3: Cable and Configure the IPv4 Network
Background / Scenario
Variable Length Subnet Mask (VLSM) was designed to avoid wasting IP addresses. With VLSM, a network is
subnetted and then re-subnetted. This process can be repeated multiple times to create subnets of various
sizes, based on the number of hosts required in each subnet. Effective use of VLSM requires address
planning.
In this Packet Tracer Physical Mode (PTPM) activity, use the 192.168.33.128/25 network address to develop
an address scheme for the network that is displayed in the topology diagram. Use VLSM to meet the IPv4
addressing requirements. After you have designed the VLSM address scheme, you will configure the
interfaces on the routers with the appropriate IP address information. The future LANS at BR2 will need to
have addresses allocated, but no interfaces will be configured at this time.
Instructions
Part 1: Examine Network Requirements
In this part, you will examine the network requirements to develop a VLSM address scheme for the network
that is displayed in the topology diagram using the 192.168.33.128/25 network address.


## Bagian 5
<!-- 2026-12-15 23:58:51 -->

=< 11.10.3 What did I learn in this module? CA BN @®
11.10.3 What did I learn in this module?
IPv4 Addressing Structure
An IPv4 address is a 32-bit hierarchical address that is made up of a network portion and a host portion. The bits within the network
portion of the address must be identical for all devices that reside in the same network. The bits within the host portion of the address
must be unique to identify a specific host within a network. A host requires a unique IPv4 address and a subnet mask to show the
network/host portions of the address. The prefix length is the number of bits set to 1 in the subnet mask. It is written in “slash notation”,
which is a “/” followed by the number of bits set to 1. Logical AND is the comparison of two bits. Only a 1 AND 1 produces a 1 and all
other combination results in a 0. Any other combination results in a 0. Within each network there are network addresses, host addresses,
and a broadcast address.
IPv4 Unicast, Broadcast, and Multicast
Unicast transmission refers to a device sending a message to one other device in one-to-one communications. A unicast packet is a
packet with a destination IP address that is a unicast address which is the address of a single recipient. Broadcast transmission refers to
a device sending a message to all the devices on a network in one-to-all communications. A broadcast packet has a destination IP
address with all ones (1s) in the host portion, or 32 one (1) bits. Multicast transmission reduces traffic by allowing a host to send a single
packet to a selected set of hosts that subscribe to a multicast group. A multicast packet is a packet with a destination IP address that is a
multicast address. IPv4 has reserved the 224.0.0.0 to 239.255.255.255 addresses as a multicast range.
Types of IPv4 Addresses
Public IPv4 addresses are globally routed between ISP routers. Not all available IPv4 addresses can be used on the internet. There are
blocks of addresses called private addresses that are used by most organizations to assign IPv4 addresses to internal hosts. Most
internal networks use private IPv4 addresses for addressing all internal devices (intranet); however, these private addresses are not
globally routable. Loopback addresses used by a host to direct traffic back to itself. Link-local addresses are more commonly known as
APIPA addresses, or self-assigned addresses. In 1981, IPv4 addresses were assigned using classful addressing: A, B, or C. Public IPv4
addresses must be unique, and are globally routed over the internet. Both IPv4 and IPv6 addresses are managed by the IANA, which
allocates blocks of IP addresses to the RIRs.
Network Segmentation


## Bagian 6
<!-- 2026-12-15 23:58:55 -->

=< 11.10.3 What did I learn in this module? CA SW |/@
@ GEVICE SENUINY d INESSaYE LO all WIE UEVICES OF! d MELWOIK IN ONE-LO-dIT CONNNUNICdUONIS. A DIOM@UCASL PACKEL NdS d UESUNGAUON Ir
address with all ones (1s) in the host portion, or 32 one (1) bits. Multicast transmission reduces traffic by allowing a host to send a single
packet to a selected set of hosts that subscribe to a multicast group. A multicast packet is a packet with a destination IP address that is a
multicast address. IPv4 has reserved the 224.0.0.0 to 239.255.255.255 addresses as a multicast range.
Types of IPv4 Addresses
Public IPv4 addresses are globally routed between ISP routers. Not all available IPv4 addresses can be used on the internet. There are
blocks of addresses called private addresses that are used by most organizations to assign IPv4 addresses to internal hosts. Most
internal networks use private IPv4 addresses for addressing all internal devices (intranet); however, these private addresses are not
globally routable. Loopback addresses used by a host to direct traffic back to itself. Link-local addresses are more commonly known as
APIPA addresses, or self-assigned addresses. In 1981, IPv4 addresses were assigned using classful addressing: A, B, or C. Public IPv4
addresses must be unique, and are globally routed over the internet. Both IPv4 and IPv6 addresses are managed by the IANA, which
allocates blocks of IP addresses to the RIRs.
Network Segmentation
In an Ethernet LAN, devices broadcast to locate other devices using ARP. Switches propagate broadcasts out all interfaces except the
interface on which it was received. Routers do not propagate broadcasts, instead each router interface connects a broadcast domain and
broadcasts are only propagated within that specific domain. A large broadcast domain is a network that connects many hosts. A problem
with a large broadcast domain is that these hosts can generate excessive broadcasts and negatively affect the network. The solution is to
reduce the size of the network to create smaller broadcast domains in a process called subnetting. These smaller network spaces are
called subnets. Subnetting reduces overall network traffic and improves network performance. An administrator may subnet by location,
between networks, or by device type.
Subnet an IPv4 Network
IPv4 subnets are created by using one or more of the host bits as network bits. This is done by extending the subnet mask to borrow
some of the bits from the host portion of the address to create additional network bits. The more host bits that are borrowed, the more
subnets that can be defined. The more bits that are borrowed to increase the number of subnets also reduces the number of hosts per
subnet. Networks are most easily subnetted at the octet boundary of /8, /16, and /24. Subnets can borrow bits from any host bit position
to create other masks.
Subnet a /16 and a /8 Prefix
In a situation requiring a larger number of subnets, an IPv4 network is required that has more hosts bits available to borrow. To create
subnets, you must borrow bits from the host portion of the IPv4 address of the existing internetwork. Starting from the left to the right
with the first available host bit, borrow a single bit at a time until you reach the number of bits necessary to create the number of subnets
required. When borrowing bits from a /16 address, start borrowing bits in the third octet, going from left to right. The first address is


## Bagian 7
<!-- 2026-12-15 23:59:00 -->

=< 11.10.3 What did I learn in this module? CA SW |/@
SUIS UI UIE MILD HUTTE UIE HUSL PULUUE! UF UIC GUUITSS LW LICdLe GUUIUVIId! TISUWYUIR VILS. THe HUIS HUSL VI Uldl dit VUIlUWEYU, UIt Hue
subnets that can be defined. The more bits that are borrowed to increase the number of subnets also reduces the number of hosts per
subnet. Networks are most easily subnetted at the octet boundary of /8, /16, and /24. Subnets can borrow bits from any host bit position
to create other masks.
Subnet a /16 and a /8 Prefix
In a situation requiring a larger number of subnets, an IPv4 network is required that has more hosts bits available to borrow. To create
subnets, you must borrow bits from the host portion of the IPv4 address of the existing internetwork. Starting from the left to the right
with the first available host bit, borrow a single bit at a time until you reach the number of bits necessary to create the number of subnets
required. When borrowing bits from a /16 address, start borrowing bits in the third octet, going from left to right. The first address is
reserved for the network address and the last address is reserved for the broadcast address.
Subnet to Meet Requirements
A typical enterprise network contains an intranet and a DMZ. Both have subnetting requirements and challenges. The intranet uses
private IPv4 addressing space. The 10.0.0.0/8 can also be subnetted using any other number of prefix lengths, such as /12, /18, /20,
etc., giving the network administrator many options. Because these devices need to be publicly accessible from the internet, the devices
in the DMZ require public IPv4 addresses. Organizations must maximize their own limited number of public IPv4 addresses. To reduce the
number of unused host addresses per subnet, the network administrator must subnet their public address space into subnets with
different subnet masks. This is known as Variable Subnet Length Masking (VLSM). Administrators must consider how many host
addresses are required for each network, and how many subnets are needed.
Variable Length Subnet Masking
Traditional subnetting might meet an organization’s needs for its largest LAN and divide the address space into an adequate number of
subnets. But it likely also results in significant waste of unused addresses. VLSM allows a network space to be divided into unequal parts.
With VLSM, the subnet mask will vary depending on how many bits have been borrowed for a particular subnet (this is the “variable” part
of the VLSM). VLSM is just subnetting a subnet. When using VLSM, always begin by satisfying the host requirements of the largest
subnet. Continue subnetting until the host requirements of the smallest subnet are satisfied. Subnets always need to be started on an
appropriate bit boundary.
Structured Design
A network administrator should study the network requirements to better plan how the IPv4 network subnets will be structured. This
means looking at the entire network, both the intranet and the DMZ, and determining how each area will be segmented. The address plan
includes determining where address conservation is needed (usually within the DMZ), and where there is more flexibility (usually within
the intranet). Where address conservation is required the plan should determine how many subnets are needed and how many hosts per
subnet. This is usually required for public IPv4 address space within the DMZ. This will most likely include using VLSM. The address plan


## Bagian 8
<!-- 2026-12-15 23:59:05 -->

=< 11.10.3 What did I learn in this module? CA SW |/@

Variable Length Subnet Masking
Traditional subnetting might meet an organization's needs for its largest LAN and divide the address space into an adeguate number of
subnets. But it likely also results in significant waste of unused addresses. VLSM allows a network space to be divided into unegual parts.
With VLSM, the subnet mask will vary depending on how many bits have been borrowed for a particular subnet (this is the “variable” part
Of the VLSM). VLSM is just subnetting a subnet. When using VLSM, always begin by satisfying the host reguirements of the largest
subnet. Continue subnetting until the host requirements of the smallest subnet are satisfied. Subnets always need to be started on an
appropriate bit boundary.
Structured Design
A network administrator should study the network requirements to better plan how the IPv4 network subnets will be structured. This
means looking at the entire network, both the intranet and the DMZ, and determining how each area will be segmented. The address plan
includes determining where address conservation is needed (usually within the DMZ), and where there is more flexibility (usually within
the intranet). Where address conservation is required the plan should determine how many subnets are needed and how many hosts per
subnet. This is usually required for public IPv4 address space within the DMZ. This will most likely include using VLSM. The address plan
includes how host addresses will be assigned, which hosts will require static IPv4 addresses, and which hosts can use DHCP for
obtaining their addressing information. Within a network, there are different types of devices that require addresses: end user clients,
servers and peripherals, servers that are accessible from the internet, intermediary devices, and gateways. When developing an IP
addressing scheme, have a set pattern of how addresses are allocated to each type of device. This helps when adding and removing
devices, filtering traffic based on IP, as well as simplifying documentation.

1 1 ' ', , ‘a

i 1 | \ a - au, 7

' f 1 art = a

| | 1 | . - S ~

J : L Tr te ‘ na m — ana — 1 £ N a 4
2. al ™ = 3 A
mei : ~ ae > See ! 4 " |
eo & “a — ig
‘ » Li ~= |
> “ Ki -
| (ye | , ‘ © a “ay, —p i . 1
~ * : : N ' t
. x LI > 1


## Bagian 9
<!-- 2026-12-15 23:59:11 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
_. S1 IM HH MEI sang, we www CO
« >

Question 1
What is the prefix length notation for the subnet mask 255.255.255.224?

O 126

Oo 125

O 2s

O 127

1 of 15 Questions
Skip All Skip Question Submit


## Bagian 10
<!-- 2026-12-15 23:59:19 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
_. S1 IM HH MEI sang, we www CO
< [a] B >

Question 2
How many valid host addresses are available on an IPv4 subnet that is configured with a /26 mask?

O 192

O 190

O 62

OQ 64

O 254

2 of 15 Questions
Skip All Skip Question Submit


## Bagian 11
<!-- 2026-12-16 00:00:34 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
_. S1 IM HH MEI sang, we www CO
< aj la @ >

Question 3
Which subnet mask would be used if 5 host bits are available?

O 255.255.255.224

O 255.255.255.128

0 255.255.255.240

© 255.255.255.0

3 of 15 Questions
Skip All Skip Question Submit


## Bagian 12
<!-- 2026-12-16 00:00:44 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ far] {a2} jas ey >

Question 4
A network administrator subnets the 192.168.10.0/24 network into subnets with /26 masks. How many equal-sized subnets are created?

O 2

O16

O 8

O 4

O 1

OQ 64

4 of 15 Questions
Skip All Skip Question Submit


## Bagian 13
<!-- 2026-12-16 00:00:53 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
— BT IM IU. 54 a ee MTI. TE CoE, a eee
€ Jar} {a2} Jas} Jaa (3 >

Question 5
What subnet mask is represented by the slash notation /20?

O 255.255.224.0

O 255.255.255.0

©  255.255.2400

0 255.255.255.192

O 255.255.255.248

5 of 15 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-12-16 00:01:05 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ [ar] (ae) {as} [aa] {as} KB >

Question 6
Which statement is true about variable-length subnet masking?

O Each subnet is the same size.

O Bits are returned, rather than borrowed, to create additional subnets.

O Subnets may only be subnetted one additional time.

O The size of each subnet may be different, depending on requirements.

6 of 15 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-16 00:01:12 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ far) (az) (as) (aa (as) {as} (Bi >

Question 7
Why does a Layer 3 device perform the ANDing process on a destination IP address and subnet mask?

O To identify the broadcast address of the destination network

O To identify the host address of the destination host

O To identify the network address of the destination network

©  Toidentify faulty frames

7 of 15 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-16 00:01:30 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ [ar] (ae) {aa} [as] (as) (as) far) (Be >

Question 8
How many usable IP addresses are available on the 192.168.1.0/27 network?

O 32

O 256

O16

0 30

O 254

O62

8 of 15 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-12-16 00:01:37 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
— BT IM IU. 54 a ee MTI. TE CoE, a eee
€ [ar] (ae) {as} [aa] (as) (as) (az) {as} (BB) >

Question 9
Which subnet mask would be used if exactly 4 host bits are available?

O 255.255.255.240

O 255.255.255.224

© 255.255.255.128

0 255.255.255.248

9 of 15 Questions
Skip All Skip Question Submit


## Bagian 18
<!-- 2026-12-16 00:01:43 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
_. Pt II 0. 4 "8.2398 1 mara Uu" Rw ja kawa ee
€ [ar] {a2} {as} [aa] (as) (ae) (az) (os) (as) Ba >

Question 10
Which two parts are components of an IPv4 address? (Choose two.)

0 Network portion

0 Broadcast portion

0 Logical portion

0 Physical portion

0 Host portion

OO supnet portion

10 of 15 Questions
Skip All Skip Question Submit


## Bagian 19
<!-- 2026-12-16 00:01:53 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ Jar} {a2} as} Jaal jas} Jas! jaz} Jas! jas aro (aii >

Question 11
If a network device has a mask of /26, how many IP addresses are available for hosts on this network?

Oo 62

O 32

O 14

O16

O 64

0 30

11 of 15 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-12-16 00:02:00 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ larl jaz} jas} Jaal |as| fas} jaz] jas} jas and far] fag >

Question 12
What does the IP address 172.17.4.250/24 represent?

© _ Network address

©O _ Host address

© _ Broadcast address

© Multicast address

12 of 15 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-12-16 00:02:36 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
€ larl jaz} jas} jaa} jas} fas} jaz} jas} jae} jaio far} jar ais >

Question 13
If a network device has a mask of /28, how many IP addresses are available for hosts on this network?

OQ 254

O 14

O 62

O 256

O 16

O 22

13 of 15 Questions
Skip All Skip Question Submit


## Bagian 22
<!-- 2026-12-16 00:02:49 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA BN @® 7
kt MI IU. Mayat aura 1." www CEE Oe. ee ee
« (an) (ae) (aa) (as) as) (ae) (ar) (aa) (an) (and (ami) (ar ECE BN »
Question 14
What is the purpose of the subnet mask in conjunction with an IP address?
O To determine the subnet to which the host belongs
O To identify whether the address is public or private
O To mask the IP address to outsiders
O To uniquely identify a host on a network
14 of 15 Questions
Skip All Skip Question Submit


## Bagian 23
<!-- 2026-12-16 00:02:56 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA SW |/@
— 5 MI IU. Mayat aura 1." www jawa Oe. ee ee
X {ar} {a2} jas} {aa} jas} {as} Jaz! Jas} jas} laid fai) jaid lara) Janal is >
Question 15
A network administrator is variably subnetting a network. The smallest subnet has a mask of 255.255.255.224. How many usable host
addresses will this subnet provide?
O 2
O30
O 14
O 62
O 6
15 of 15 Questions
Skip All Skip Question Submit


## Bagian 24
<!-- 2026-12-16 00:03:02 -->

=< 11.10.4 Module Quiz - IPv4 Addressing CA %Nn @®

kt MI IU. Mayat aura 1." www CEE Oe. ee ee
« (an far) (as) (au) (os) (ae) far) (oa) (oo) ena) far) (eng ena) fan) (en PERIKANAN »

(.

You have scored 53%.
You have not passed the exam.
Select Reset to retake the exam. Remember that you can return to the module for reference or to retake the exam at any time.
Review Assessment


## Bagian 25
<!-- 2026-12-16 00:03:04 -->

=< 11.10.4 Module Quiz - IPv4 Addressing @ A| &en ® ~
0) sO EE. SA ee MTI. 1 waw wa eee
Module Quiz - IPv4 Addressing
@ Instructions:
» The exam consists of 15 questions and 70% is required to pass.
» You have unlimited attempts to pass the exam.
» You have no time limit per attempt to pass the exam.

