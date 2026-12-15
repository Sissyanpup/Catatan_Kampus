
## Bagian 1
<!-- 2026-12-13 18:28:49 -->

=< 9.0.1 Why should | take this module? CA SW |/@
9.0.1 Why should I take this module?
Welcome to Address Resolution!
Hosts and routers both create routing tables to ensure that they can send and receive data across networks. So how does this
information get created in a routing table? As a network administrator, you could enter these MAC and IP addresses manually. But that
would take a lot of time and the likelihood of making a few mistakes is great. Are you thinking that there must be some way that this could
be done automatically, by the hosts and routers themselves? Of course, you are correct! And even though it is automatic, you must still
understand how this works, because you may have to troubleshoot a problem, or worse, your network could be attacked by a threat
actor. Are you ready to learn about address resolution? This module has several very good videos to help explain the concepts, as well as
three Packet Tracer activities to cement your understanding. Why wait?
li \ 1 Dee a NN x 3
VER - “ : . Pi : — 1
| | « | 4 1 “ “ . Ss
| f | or si
1 ' | a = - ~ ~ 4
J ; r wir a “Ng = ow ™ » : | 4
~ 5 ~ 8
| 1 £ ~ PA Pa | ) Name 7a! . © ,
| Nag sa ,. » "ae j . r , |
t ‘ + . - ~
| (re 1 n 1 © he =, 3 i . 1
> " | | i j
, . V : h


## Bagian 2
<!-- 2026-12-13 18:28:53 -->

=< 9.0.2 What will | learn to do in this module? CA! Dm @®
| uu 4 ‘ AN » .
| } | .
1 | It | , | H | "8, o wry
9.0.2 What will | learn to do in this module?
Module Title: Address Resolution
Module Objective: Explain how ARP and ND enable communication on a network.
Topic Title Topic Objective
MAC and IP Compare the roles of the MAC address and the IP address.
ARP Describe the purpose of ARP.
Neighbor Discovery Describe the operation of IPv6 neighbor discovery.


## Bagian 3
<!-- 2026-12-13 18:28:59 -->

=< 9.1.1 Destination on Same Network CA SW |/@

9.1.1 Destination on Same Network
Sometimes a host must send a message, but it only knows the IP address of the destination device. The host needs to know the MAC
address of that device, but how can it be discovered? That is where address resolution becomes critical.
There are two primary addresses assigned to a device on an Ethernet LAN:

+ Physical address (the MAC address) - Used for NIC to NIC communications on the same Ethernet network.

+ Logical address (the IP address) - Used to send the packet from the source device to the destination device. The destination IP

address may be on the same IP network as the source or it may be on a remote network.

Layer 2 physical addresses (i.e., Ethernet MAC addresses) are used to deliver the data link frame with the encapsulated IP packet from
one NIC to another NIC that is on the same network. If the destination IP address is on the same network, the destination MAC address
will be that of the destination device.
Consider the following example using simplified MAC address representations.

192.168.10.10/24 192.168.10.0/24 192.168.10.11/24

——
4 aa-aa-aa 55-55-55 ee
Destination MAC | Source MAC | Source IPv4 | Destination IPv4
55-55-55 | aa-aa-aa 192.168.10.10 192.168.10.11


## Bagian 4
<!-- 2026-12-13 18:29:02 -->

=< 9.1.1 Destination on Same Network CA SW |/@
address may be on the same IP network as the source or it may be on a remote network.

Layer 2 physical addresses (i.e., Ethernet MAC addresses) are used to deliver the data link frame with the encapsulated IP packet from
one NIC to another NIC that is on the same network. If the destination IP address is on the same network, the destination MAC address
will be that of the destination device.
Consider the following example using simplified MAC address representations.

192.168.10.10/24 192.168.10.0/24 192.168.10.11/24

ah
———
4 aa-aa-aa 55-55-55 ee
Destination MAC | Source MAC | Source IPv4 | Destination IPv4

| 55-55-55 | aa-aa-aa 192.168.10.10 192.168.10.11
In this example, PC1 wants to send a packet to PC2. The figure displays the Layer 2 destination and source MAC addresses and the
Layer 3 IPv4 addressing that would be included in the packet sent from PC1.
The Layer 2 Ethernet frame contains the following:

+ Destination MAC address - This is the simplified MAC address of PC2, 55-55-55.

+ Source MAC address - This is the simplified MAC address of the Ethernet NIC on PC1, aa-aa-aa.
The Layer 3 IP packet contains the following:


## Bagian 5
<!-- 2026-12-13 18:29:06 -->

=< 9.1.1 Destination on Same Network CA SW |/@
Ben | ana | 192.168.10.10 | 192.168.10.11 |
In this example, PC1 wants to send a packet to PC2. The figure displays the Layer 2 destination and source MAC addresses and the
Layer 3 IPv4 addressing that would be included in the packet sent from PC1.
The Layer 2 Ethernet frame contains the following:
+ Destination MAC address - This is the simplified MAC address of PC2, 55-55-55.
+ Source MAC address - This is the simplified MAC address of the Ethernet NIC on PC1, aa-aa-aa.
The Layer 3 IP packet contains the following:
+ Source IPv4 address - This is the IPv4 address of PC1, 192.168.10.10.
+ Destination IPv4 address - This is the IPv4 address of PC2, 192.168.10.11.
| ie " - ‘ a. wi
1 on |
) } f | 1 - ~ + bad 1
\ “Ted iy LX . 1, 7
vn rs “ : Li “ | ng. |.
|| - | ’ ‘ $ a
1 | | \ ‘ > NN — "
» PP 2 Ss
| ( Ma UN
J Ia 5
‘ . r > \ = Se ay :
- , JR 7 Pe
| ) ‘ a > , aS TN = j | ng r
5 Im “ ae ¢ . g x
K . * .
da = 5 :


## Bagian 6
<!-- 2026-12-13 18:29:09 -->

=< 9.1.2 Destination on Remote Network CA SW |/@
9.1.2 Destination on Remote Network
When the destination IP address (IPv4 or IPv6) is on a remote network, the destination MAC address will be the address of the host
default gateway (i.e., the router interface).
Consider the following example using a simplified MAC address representation.
Cm
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
4 “= A 225 3 ~— |) Ta ay 10 f |
Po?) KP —— = si >< = ka Pe?
G0/0/0 : G0/0/1 G0/0/1 G0/0/0
— 10 R1 30/011 R2 aro oe
aa-aa-aa bb-bb-bb CC-Ccc-cc dd-dd-dd ee-ee-ee
Destination | Source Destination
MAC | MAC | SELES | IPv4
bb-bb-bb | aa-aa-aa | 192.168.10.10 | 10.1.1.10 |
In this example, PC1 wants to send a packet to PC2. PC2 is located on remote network. Because the destination IPv4 address is not on
the same local network as PC1, the destination MAC address is that of the local default gateway on the router.
Routers examine the destination IPv4 address to determine the best path to forward the IPv4 packet. When the router receives the
Ethernet frame, it de-encapsulates the Layer 2 information. Using the destination IPv4 address, it determines the next-hop device, and
then encapsulates the IPv4 packet in a new data link frame for the outgoing interface.
In our example, R1 would now encapsulate the packet with new Layer 2 address information as shown in the figure.


## Bagian 7
<!-- 2026-12-13 18:29:22 -->

=< 9.1.2 Destination on Remote Network CA SW |/@
mlmawownag sss
In this example, PC1 wants to send a packet to PC2. PC2 is located on remote network. Because the destination IPv4 address is not on
the same local network as PC1, the destination MAC address is that of the local default gateway on the router.
Routers examine the destination IPv4 address to determine the best path to forward the IPv4 packet. When the router receives the
Ethernet frame, it de-encapsulates the Layer 2 information. Using the destination IPv4 address, it determines the next-hop device, and
then encapsulates the IPv4 packet in a new data link frame for the outgoing interface.
In our example, R1 would now encapsulate the packet with new Layer 2 address information as shown in the figure.
Cm
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
4 ——, A .225 5 ~ A ———— Fi
Pci Bie — a — ht kd PC2
G0/0/0 : G0/0/1 G0/0/1 G0/0/0
hh RI ae 55-55-55 :,
aa-aa-aa bb-bb-bb CC-Ccc-cc dd-dd-dd ee-ee-ee
Destination | Source Destination
MAC | MAC | SEHD IAS | IPv4
The new destination MAC address would be that of the R2 GO/0/1 interface and the new source MAC address would be that of the R1
GO/0/1 interface.
Along each link in a path, an IP packet is encapsulated in aframe. The frame is specific to the data link technology that is associated with
that link, such as Ethernet. If the next-hop device is the final destination, the destination MAC address will be that of the device Ethernet


## Bagian 8
<!-- 2026-12-13 18:29:32 -->

=< 9.1.2 Destination on Remote Network CA SW |/@
bb-bb-bb cc-cc-cc MM dd-dd-dd ee-ee-ee
Destination | Source Destination
MAC | MAC | SEHD IAS | IPv4
dd-dd-dd |cc-ce-cc | 192.168.10.10 | 10.1.1.10 |
The new destination MAC address would be that of the R2 GO/0/1 interface and the new source MAC address would be that of the R1
GO0/0/1 interface.
Along each link in a path, an IP packet is encapsulated in a frame. The frame is specific to the data link technology that is associated with
that link, such as Ethernet. If the next-hop device is the final destination, the destination MAC address will be that of the device Ethernet
NIC, as shown in the figure.
Comm
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
—- A .225 ~ A SS | |
Pc Bid — 2 — ha lag PC2
G0/0/0 " G0/0/1 G0/0/1 G0/0/0
— 10 R1 30/011 R2 aro oe
aa-aa-aa bb-bb-bb CC-Ccc-cc dd-dd-dd ee-ee-ee
Destination | Source | Destination
MAC | MAC | Semen an IPv4


## Bagian 9
<!-- 2026-12-13 18:29:36 -->

=< 9.1.2 Destination on Remote Network CA SW |/@
Crome)
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
PCT 10 = SS 226 al a ny PC2'
5 G0/0/0 : G0/0/1 G0/0/1 G0/0/0
ahh RI SEA _ re 55-55-55 poe
aa-aa-aa bb-bb-bb CC-Ccc-cc dd-dd-dd ee-ee-ee
Destination | Source | Destination
MAC | MAC | Semen an IPv4
How are the IP addresses of the IP packets in a data flow associated with the MAC addresses on each link along the path to the
destination? For IPv4 packets, this is done through a process called Address Resolution Protocol (ARP). For IPv6 packets, the process is
ICMPv6 Neighbor Discovery (ND).
t 7. &
. > “
| N ,


## Bagian 10
<!-- 2026-12-13 18:29:42 -->

=< 9.1.3 Packet Tracer - Identify MAC and IP Addresses CA SW |/@
9.1.3 Packet Tracer - Identify MAC and IP Addresses
In this Packet Tracer, activity you will complete the following objectives:
« Gather PDU Information for Local Network Communication
+ Gather PDU Information for Remote Network Communication
This activity is optimized for viewing PDUs. The devices are already configured. You will gather PDU information in simulation mode and
answer a series of questions about the data you collect.
B Identify MAC and IP Addresses + Identify MAC and IP Addresses
J t 3 Se ha ~ =a Pa
1 ; au - ~*~ Tag . NN
= KA ‘ ° “ o =a P3 2 r 11 dr Saga
ie | hd \" > 4
> » i | "—
|| 7 . , - -— 4 .


## Bagian 11
<!-- 2026-12-13 18:29:47 -->

IR ALAMI NY
Packet Tracer - Identify MAC and IP Addresses
Objectives
Part 1: Gather PDU Information for Local Network Communication
Part 2: Gather PDU Information for Remote Network Communication
Background
This activity is optimized for vewing PDUs. The devices are already configured. You will gather PDU
information in simulation mode and answer a series of questions about the data you collect.
Instructions
Part 1: Gather PDU Information for Local Network Communication
Note: Review the Reflection Questions in Part 3 before proceeding with Part 1. It will give you an idea of the
type of information you will need to gather PDU information as a packet travels from 172.16.31.5 to
172.16.31.2.
a. Click 172.16.31.5 and open the Command Prompt.
b. Enter the ping 172.16.31.2 command.
c. Switch to simulation mode and repeat the ping 172.16.31.2 command. A PDU appears next to
172.16.31.5.
d. Click the PDU and note the following information from the OSI Model and Outbound PDU Layer tabs:
o Destination MAC Address: 000C:85CC:1DA7
o Source MAC Address: 00D0:D311:C788
o Source IP Address: 172.16.31.5
o Destination IP Address: 172.16.31.2
o At Device: 172.16.31.5
e. Click Capture / Forward (the right arrow followed by a vertical bar) to move the PDU to the next
device. Gather the same information from Step 1d. Repeat this process until the PDU reaches its
destination. Record the PDU information you gathered into a spreadsheet using a format like the table
shown below:
Example Spreadsheet Format
Laos | meme || seme | sari | mae |


## Bagian 12
<!-- 2026-12-13 18:29:54 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA BN @®
h 1 . | | | 1 4 »
} ‘ It | , ary "8, 2 wre $ “aa
' fi | ‘ q . ? 4 7 1 \
Question 1
What destination MAC address would be included in a frame sent from a source device to a destination device on the same local
network?
O The MAC address of the destination device.
O A broadcast MAC address of FF-FF-FF-FF-FF-FF.
O The MAC address of the local router interface.
1 of 3 Questions
Skip All Skip Question Submit


## Bagian 13
<!-- 2026-12-13 18:30:07 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA BN @®
h 1 a | | 1 4 hd
| ‘ It | . ary "8, o wry $ “aa
Vi 1g bd Fi * ; \
< [a] @ >
Question 2
What destination MAC address would be included in a frame sent from a source device to a destination device on a remote local
network?
O The MAC address of the local router interface.
O The MAC address of the destination device.
O A broadcast MAC address of FF-FF-FF-FF-FF-FF.
2 of 3 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-12-13 18:30:16 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA SW |/@
| | 7 ki it~ . F
| ‘ It | , ary "8, 2 wre — “aa
v/ 1g bd Fi * ; \
SN >
Question 2
What destination MAC address would be included in a frame sent from a source device to a destination device on a remote local
network?
| © The MAC address of the local router interface.
O The MAC address of the destination device.
O A broadcast MAC address of FF-FF-FF-FF-FF-FF.
2 of 3 Questions


## Bagian 15
<!-- 2026-12-13 18:30:18 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA BN | @
4 | ; | 1 4 "
} ‘ It | , ary "8, 2 wre $ “aa
Vi 1g bd Fi * ; \
< aj [ee] Ia >
Question 3
What two protocols are used to determine the MAC address of a known destination device IP address (IPv4 and IPv6)?
O nD
O sarP
OO ons
DO DHcP
3 of 3 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-13 18:30:25 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA SW |/@
| | ‘ ey ae 2 “
| lt | ary "8, » we “55
(A 1g bd ? 4 * : |
< aj la @ >
Question 3
What two protocols are used to determine the MAC address of a known destination device IP address (IPv4 and IPv6)?
| MH ARP j
DO ons
DO orcp
3 of 3 Questions


## Bagian 17
<!-- 2026-12-13 18:30:50 -->

=< 9.1.4 Check Your Understanding - MAC and IP CA SW |/@
a |
< {ar} fe) (co) TE >
You have scored 100%.
Congratulations, you have passed the exam.


## Bagian 18
<!-- 2026-12-13 18:30:55 -->

=< 9.2.1 ARP Overview CA BN @®
9.2.1 ARP Overview
If your network is using the IPv4 communications protocol, the Address Resolution Protocol, or ARP, is what you need to map IPv4
addresses to MAC addresses. This topic explains how ARP works.
Every IP device on an Ethernet network has a unique Ethernet MAC address. When a device sends an Ethernet Layer 2 frame, it contains
these two addresses:
+ Destination MAC address - The Ethernet MAC address of the destination device on the same local network segment. If the
destination host is on another network, then the destination address in the frame would be that of the default gateway (i.e., router).
+ Source MAC address - The MAC address of the Ethernet NIC on the source host.
The figure illustrates the problem when sending a frame to another host on the same segment on an IPv4 network.
I need to send information to 192.168.1.7, but | only have the IP address. | don't know the MAC
address of the device that has that IP.
Gg J cet)
AMO ALO AZ CIMA AMM ALO 4 OIA


## Bagian 19
<!-- 2026-12-13 18:30:59 -->

=< 9.2.1 ARP Overview CA BN @®
destination host is on another network, then the destination address in the frame would be that of the default gateway (i.e., router).
+ Source MAC address - The MAC address of the Ethernet NIC on the source host.
The figure illustrates the problem when sending a frame to another host on the same segment on an IPv4 network.
I need to send information to 192.168.1.7, but | only have the IP address. | don't know the MAC
address of the device that has that IP.
rf a
192.168.1.5/24 192.168.1.8/24
Fi a
192.168.1.6/24 192.168.1.7/24
Tan cand a narteat ta annthar hnet an the cama Incal IDUA notwinrl’ a hact miict “now the IDwA adidrace and the MAP adidrace af tha


## Bagian 20
<!-- 2026-12-13 18:31:02 -->

=< 9.2.1 ARP Overview CA! BN  @® 7
2 »
192.168.1.6/24 192.168.1.7/24
To send a packet to another host on the same local IPv4 network, a host must know the IPv4 address and the MAC address of the
destination device. Device destination IPv4 addresses are either known or resolved by device name. However, MAC addresses must be
discovered.
A device uses Address Resolution Protocol (ARP) to determine the destination MAC address of a local device when it knows its IPv4
address.
ARP provides two basic functions:
+ Resolving IPv4 addresses to MAC addresses
+ Maintaining a table of IPv4 to MAC address mappings
. > +
> 7 4 , cc Yama
5 » 1.


## Bagian 21
<!-- 2026-12-13 18:31:06 -->

=< 9.2.2 ARP Functions CA! BN  @® 7
ON IT Oe Ii ee singh “ee
9.2.2 ARP Functions
When a packet is sent to the data link layer to be encapsulated into an Ethernet frame, the device refers to a table in its memory to find
the MAC address that is mapped to the IPv4 address. This table is stored temporarily in RAM memory and called the ARP table or the
ARP cache.
The sending device will search its ARP table for a destination IPv4 address and a corresponding MAC address.
« If the packet's destination IPv4 address is on the same network as the source IPv4 address, the device will search the ARP table for
the destination IPv4 address.
« If the destination IPv4 address is on a different network than the source IPv4 address, the device will search the ARP table for the
IPv4 address of the default gateway.
In both cases, the search is for an IPv4 address and a corresponding MAC address for the device.
Each entry, or row, of the ARP table binds an IPv4 address with a MAC address. We call the relationship between the two values a map.
This simply means that you can locate an IPv4 address in the table and discover the corresponding MAC address. The ARP table
temporarily saves (caches) the mapping for the devices on the LAN.
If the device locates the IPv4 address, its corresponding MAC address is used as the destination MAC address in the frame. If there is no
entry is found, then the device sends an ARP request.
Click Play in the figure to see an animation of the ARP function.


## Bagian 22
<!-- 2026-12-13 18:31:10 -->

=< 9.2.2 ARP Functions CA SW |/@
If the device locates the IPv4 address, its corresponding MAC address is used as the destination MAC address in the frame. If there is no
entry is found, then the device sends an ARP reguest.
Click Play in the figure to see an animation of the ARP function.
a fd
192.168.1.5 192.168.1.8
2. a
192.168.1.6 192.168.1.7
ai. <a»


## Bagian 23
<!-- 2026-12-13 18:31:15 -->

=< 9.2.2 ARP Functions CA SW |/@
a “pg
192.168.1.6 192.168.1.7
pot "4 ‘ a ‘ © /
YA | ef , , Tr. e : J
M ‘ , 1 . .? , , iy z
Ld | Jb ° “ : ° : — 1
| | . | 1 1 1 " mt 5
| i 1 | , " Pp
f ALA - ae NG
‘ wf « ~ ut ~™ »
Ct 11 “ , 2» . . _f
” | - tel Aa wd Sear: .
J bs , 1
4 + “ = —


## Bagian 24
<!-- 2026-12-13 18:31:19 -->

=< 9.2.3 Video - ARP Request CA SW |/@
9.2.3 Video - ARP Reguest
An ARP request is sent when a device needs to determine the MAC address that is associated with an IPv4 address, and it does not have
an entry for the IPv4 address in its ARP table.
ARP messages are encapsulated directly within an Ethernet frame. There is no IPv4 header. The ARP request is encapsulated in an
Ethernet frame using the following header information:
+ Destination MAC address - This is a broadcast address FF-FF-FF-FF-FF-FF requiring all Ethernet NICs on the LAN to accept and
process the ARP request.
+ Source MAC address - This is MAC address of the sender of the ARP request.
- Type - ARP messages have a type field of 0x806. This informs the receiving NIC that the data portion of the frame needs to be
Passed to the ARP process.
Because ARP requests are broadcasts, they are flooded out all ports by the switch, except the receiving port. All Ethernet NICs on the
LAN process broadcasts and must deliver the ARP request to its operating system for processing. Every device must process the ARP
request to see if the target IPv4 address matches its own. A router will not forward broadcasts out other interfaces.
Only one device on the LAN will have an IPv4 address that matches the target IPv4 address in the ARP request. All other devices will not
reply.
Click Play in the figure to view a demonstration of an ARP request for a destination IPv4 address that is on the local network.
This video will cover an ARP request for a MAC address.


## Bagian 25
<!-- 2026-12-13 18:31:24 -->

=< 9.2.3 Video - ARP Request CA SW |/@
request to see if the target IPv4 address matches its own. A router will not forward broadcasts out other interfaces.
Only one device on the LAN will have an IPv4 address that matches the target IPv4 address in the ARP request. All other devices will not
reply.
Click Play in the figure to view a demonstration of an ARP request for a destination IPv4 address that is on the local network.
Video - ARP Operation - ARP Request
This video will cover an ARP request for a MAC address.
Transcript
Follow along using the transcript.


## Bagian 26
<!-- 2026-12-13 18:31:28 -->

=< 9.2.3 Video - ARP Request €'Q2\/%nNn\'@® v
Video - ARP Operation - ARP Request
This video will cover an ARP request for a MAC address.
Transcript
Follow along using the transcript.


## Bagian 27
<!-- 2026-12-13 18:31:45 -->

=< 9.2.4 Video - ARP Operation - ARP Reply @ A| &en ® ~

9.2.4 Video - ARP Operation - ARP Reply
Only the device with the target IPv4 address associated with the ARP request will respond with an ARP reply. The ARP reply is
encapsulated in an Ethernet frame using the following header information:

+ Destination MAC address - This is the MAC address of the sender of the ARP request.

+ Source MAC address - This is the MAC address of the sender of the ARP reply.

+ Type - ARP messages have a type field of 0x806. This informs the receiving NIC that the data portion of the frame needs to be

passed to the ARP process.
Only the device that originally sent the ARP request will receive the unicast ARP reply. After the ARP reply is received, the device will add
the IPv4 address and the corresponding MAC address to its ARP table. Packets destined for that IPv4 address can now be encapsulated
in frames using its corresponding MAC address.
If no device responds to the ARP request, the packet is dropped because a frame cannot be created.
Entries in the ARP table are time stamped. If a device does not receive a frame from a particular device before the timestamp expires, the
entry for this device is removed from the ARP table.
Additionally, static map entries can be entered in an ARP table, but this is rarely done. Static ARP table entries do not expire over time
and must be manually removed.
Note: IPv6 uses a similar process to ARP for IPv4, known as ICMPv6 Neighbor Discovery (ND). IPv6 uses neighbor solicitation and
neighbor advertisement messages, similar to IPv4 ARP requests and ARP replies.
Click Play in the figure to view a demonstration of an ARP reply.
deo — ARP Oneration — ARP Ren


## Bagian 28
<!-- 2026-12-13 18:31:49 -->

=< 9.2.4 Video - ARP Operation - ARP Reply CA SW |/@
Note: IPv6 uses a similar process to ARP for IPv4, known as ICMPv6 Neighbor Discovery (ND). IPv6 uses neighbor solicitation and
neighbor advertisement messages, similar to IPv4 ARP requests and ARP replies.
Click Play in the figure to view a demonstration of an ARP reply.
Video - ARP Operation - ARP Reply
This video will cover an ARP reply:in response to an ARP reguest.
Transcript
Follow along using the transcript.
|


## Bagian 29
<!-- 2026-12-13 18:32:15 -->

=< 9.2.5 Video - ARP Role in Remote Communications CA SW |/@
9.2.5 Video - ARP Role in Remote Communications
When the destination IPv4 address is not on the same network as the source IPv4 address, the source device needs to send the frame to
its default gateway. This is the interface of the local router. Whenever a source device has a packet with an IPv4 address on another
network, it will encapsulate that packet in a frame using the destination MAC address of the router.
The IPv4 address of the default gateway is stored in the IPv4 configuration of the hosts. When a host creates a packet for a destination, it
compares the destination IPv4 address and its own IPv4 address to determine if the two IPv4 addresses are located on the same Layer 3
network. If the destination host is not on its same network, the source checks its ARP table for an entry with the IPv4 address of the
default gateway. If there is not an entry, it uses the ARP process to determine a MAC address of the default gateway.
Click Play to view a demonstration of an ARP request and ARP reply associated with the default gateway.
This video will cover how an ARP request will provide a host the MAC
address of the default gateway.


## Bagian 30
<!-- 2026-12-13 18:32:31 -->

=< 9.2.5 Video - ARP Role in Remote Communications ee QQ BEN @
Click Play to view a demonstration of an ARP request and ARP reply associated with the default gateway.
SS SSSSsssssssssssssssssssssssssssssss.ss606088080808808866jeo——_e_j T|'
5 © 3:00/3-00 x Bo
Transcript
Follow along using the transcript.
Show Transcript


## Bagian 31
<!-- 2026-12-13 18:32:40 -->

=< 9.2.6 Removing Entries from an ARP Table CA SW |/@
9.2.6 Removing Entries from an ARP Table
For each device, an ARP cache timer removes ARP entries that have not been used for a specified period of time. The times differ
depending on the operating system of the device. For example, newer Windows operating systems store ARP table entries between 15
and 45 seconds, as illustrated in the figure.
192.168.1.120/24
MAC 00-0B
DO
| will remove this ARP entry if | have not used it within 15 to
45 seconds.
Ia s1 -
» a
192.168.1.110/24 192.168.1.50/24
MAC 00-0A 192.168.1.1/24 MAC 00-0C
MAC 00-0D
, G0/0/0
PC A's ARP Cache ar
— Internet

IPv4 Address MAC Address 21

192.168.1.1 00:0D

Alinta: MAAC adidrassas-ora- chortanad for Aamoancivaian.niumasac


## Bagian 32
<!-- 2026-12-13 18:32:43 -->

=< 9.2.6 Removing Entries from an ARP Table CA SW |/@
» a
192.168.1.110/24 192.168.1.50/24
MAC 00-0A 192.168.1.1/24 MAC 00-0C
MAC 00-0D
G0/0/0
PC A's ARP Cache |
ere)

IPv4 Address MAC Address
192.168.1.1 00:0D
Note: MAC addresses are shortened for demonstration purposes.

Commands may also be used to manually remove some or all of the entries in the ARP table. After an entry has been removed, the

process for sending an ARP request and receiving an ARP reply must occur again to enter the map in the ARP table.

Yr ‘ Li 3

| | | \ 1 > ;
! SAN - SN -
i] « 1 "aa > ~ wa | NN BN > ri = :
Nag” 1 AN » % ud 1 © <= rd “— ™ 4 f '
o | : ENYA ‘ FN — P j
| > » . / . : ;


## Bagian 33
<!-- 2026-12-13 18:32:48 -->

=< 9.2.7 ARP Tables on Networking Devices CA! Dm @®
9.2.7 ARP Tables on Networking Devices
On a Cisco router, the show ip arp command is used to display the ARP table, as shown in the figure.
R1# show ip arp
Protocol Address Age (min) Hardware Addr Type Interface
Internet 192.168.10.1 - a@e@.af@d.e140 ARPA GigabitEthernet@/0/0
Internet 209.165.200.225 - a@e@.af@d.e141 ARPA GigabitEthernet@/0/1
Internet 209.165.200.226 1 a@3d.6fe1.9d91 ARPA GigabitEthernet@/0/1
R1#
On a Windows 10 PC, the arp -a command is used to display the ARP table, as shown in the figure.
C:\Users\PC> arp -a
Interface: 192.168.1.124 --- 0x19
Internet Address Physical Address Type
192.168.1.1 c8-d7-19-cc-a0-36 dynamic
192.168.1.101 @8-3e-0c-f5-f7-77 dynamic
192.168.1.110 @8-3e-0c-f5-f7-56 dynamic
192.168.1.112 ac-b3-13-4a-bd-do dynamic
192.168.1.117 93-3e-0c-f5-f7-5c dynamic
192.168.1.126 24-77-@3-45-5d-c4 dynamic
192.168.1.146 94-57-a5-0c-5b-02 dynamic
192.168.1.255 F¥-fF-fF-FF-FF-FF static
224.0.0.22 @1-00-Se-00-00-16 static
224.@.0.251 @1-00-5e-00-00-fb static


## Bagian 34
<!-- 2026-12-13 18:32:52 -->

=< 9.2.7 ARP Tables on Networking Devices CA BN @®
On a Windows 10 PC, the arp -a command is used to display the ARP table, as shown in the figure.

C:\Users\PC> arp -a

Interface: 192.168.1.124 --- 0x19
Internet Address Physical Address Type
192.168.1.1 c8-d7-19-cc-a0-36 dynamic
192.168.1.101 @8-3e-0c-f5-f7-77 dynamic
192.168.1.110 @8-3e-0c-f5-f7-56 dynamic
192.168.1.112 ac-b3-13-4a-bd-d@ dynamic
192.168.1.117 @8-3e-0c-f5-f7-5c dynamic
192.168.1.126 24-77-@3-45-5d-c4 dynamic
192.168.1.146 94-57-a5-0c-5b-02 dynamic
192.168.1.255 £-fF-FF-fF-fF-FF static
224.0.0.22 @1-00-Se-00-00-16 static
224.@.0.251 @1-00-5e-00-00-fb static
239.255.255.250 @1-00-5e-7f-ff-fa static
255.255.255.255 F¥-F-fF-fF-FF-fF static

C: \Users\PC>

IM 9) ber ro Se . ~~ im | k
Ne / ', ~\ 4 & 4 1 . %y . 4 ka NN a |
ry | H . 1 an EN =" ' > - Ps Na ih. “ "
( +e a , "5. | 1 ro = 7 / - 7 sj d % % ~ Ng
1 3 | L . 5
“ > , » - . “ 1 i


## Bagian 35
<!-- 2026-12-13 18:32:55 -->

=< 9.2.8 ARP Issues - ARP Broadcasts and ARP Spoofing CA SW |/@
9.2.8 ARP Issues - ARP Broadcasts and ARP Spoofing
As a broadcast frame, an ARP request is received and processed by every device on the local network. On a typical business network,
these broadcasts would probably have minimal impact on network performance. However, if a large number of devices were to be
powered up and all start accessing network services at the same time, there could be some reduction in performance for a short period
of time, as shown in the figure. After the devices send out the initial ARP broadcasts and have learned the necessary MAC addresses,
any impact on the network will be minimized.
All devices powered on at the same time
Shared Media (multiple access)
. 2 a “
ARP broadcasts can flood the local
media.


## Bagian 36
<!-- 2026-12-13 18:33:00 -->

=< 9.2.8 ARP Issues - ARP Broadcasts and ARP Spoofing CA SW |/@
. “ “ “
ARP broadcasts can flood the local
media.
” a (/
In some cases, the use of ARP can lead to a potential security risk. A threat actor can use ARP spoofing to perform an ARP poisoning
attack. This is a technique used by a threat actor to reply to an ARP request for an IPv4 address that belongs to another device, such as
the default gateway, as shown in the figure. The threat actor sends an ARP reply with its own MAC address. The receiver of the ARP reply
will add the wrong MAC address to its ARP table and send these packets to the threat actor.
Enterprise level switches include mitigation techniques known as dynamic ARP inspection (DAI). DAI is beyond the scope of this course.
192.168.1.120/24
MAC 00-0B
.
ARP Request: | need the MAC address of | will send an ARP reply and pretend to
default gateway, 192.168.1.1 be the default gateway! ;


## Bagian 37
<!-- 2026-12-13 18:33:12 -->

=< 9.2.8 ARP Issues - ARP Broadcasts and ARP Spoofing CA SW |/@
2”
ARP Request: | need the MAC address of | will send an ARP reply and pretend to
default gateway, 192.168.1.1 be the default gateway!
se
rr
» 5 (4
192.168.1.110/24 192.168.1.50/24
MAC 00-0A MAC 00-0C
G0/0/0 7
~~
a
R1 Network
192.168.1.1/24
MAC 00-0D
Note: MAC addresses are shortened for demonstration purposes.


## Bagian 38
<!-- 2026-12-13 18:33:25 -->

=< 9.2.9 Packet Tracer - Examine the ARP Table CA SW |/@
|. Et BOM: eee ant waw aa awan
9.2.9 Packet Tracer - Examine the ARP Table
In this Packet Tracer, activity you will complete the following objectives:
+ Examine an ARP Request
- Examine a Switch MAC Address Table
+ Examine the ARP Process in Remote Communications
This activity is optimized for viewing PDUs. The devices are already configured. You will gather PDU information in simulation mode and
answer a series of questions about the data you collect.
B Examine the ARP Table & Examine the ARP Table
y 1 “NN “ “~ . ~ ms, G —, » fi
VI ‘ ~ = » AN ~ eres "In 4 an 1
«8 ss , “ 2 8 ~~ 3 hn 2 * a7 r , ‘ ;
i» . + ! ae “ Ng: SA ;
> * ' "2
i 7 . , : - & “ .


## Bagian 39
<!-- 2026-12-13 18:33:30 -->

=< 9.2.10 Check Your Understanding - ARP CA BN @® 7
— TK IM IU. 54 ee MTI. TE ja a eee
< @ >
Question 1
What two functions are provided by ARP? (Choose two.)
0 Maintains a table of IPv6 to MAC address mappings
0 Maintains a table of IPv4 to MAC address mappings
0 Resolves IPv4 addresses to domain names
0 Resolves IPv4 addresses to MAC addresses
0 Maintains a table of IPv4 address to domain names
0 Resolves IPv6 addresses to MAC addresses
1 of 5 Questions
Skip All Skip Question Submit


## Bagian 40
<!-- 2026-12-13 18:34:05 -->

=< 9.2.10 Check Your Understanding - ARP CA BN @® 7
— 5 BS EC a A Ps Te kw Op OLE, To eee
< [a| B >

Question 2
Where is the ARP table stored on a device?

© ROM

© Flash

OQ  NVRAM

O- RAM

2 of 5 Questions
Skip All Skip Question Submit


## Bagian 41
<!-- 2026-12-13 18:34:15 -->

=< 9.2.10 Check Your Understanding - ARP CA SW |/@
oo. Kr | 0. Lyn. ara 1” aw jawa “wav “5 an
< [ai] ea B >
Question 3
Which statement is true about ARP?
O An ARP cache cannot be manually deleted.
O ARP entries are cached permanently.
O ARP entries are cached temporarily.
3 of 5 Questions
Skip All Skip Question Submit


## Bagian 42
<!-- 2026-12-13 18:34:40 -->

=< 9.2.10 Check Your Understanding - ARP CA SW |/@
oo. Kr | 0. Lyn. ara 1” aw jawa “wav “5 an
«X Jar} {a2} jas aa >
Question 4
Which command could be used on a Cisco router to view its ARP table?
O show arp table
O arp-a
O arp-d
O show ip arp
4 of 5 Questions
Skip All Skip Question Submit


## Bagian 43
<!-- 2026-12-13 18:34:49 -->

=< 9.2.10 Check Your Understanding - ARP CA SW |/@
oo. Kr | 0. Lyn. ara 1” aw jawa “wav “5 an
X far} {a2} Jas} Jaa 38 >
Question 5
What is an attack using ARP?
O ARP hopping attacks
© _ ARP broadcasts
© _ ARP poisoning
© ARP starvation
5 of 5 Questions
Skip All Skip Question Submit


## Bagian 44
<!-- 2026-12-13 18:35:12 -->

=< 9.2.10 Check Your Understanding - ARP CA SW |/@
oo. Kr | 0. Lyn. ara 1” aw jawa “wav “5 an
« (an) (ae) (as) (an (os). KEREN >
100%
You have scored 100%.
Congratulations, you have passed the exam.


## Bagian 45
<!-- 2026-12-13 18:35:19 -->

=< 9.3.1 Video - IPv6 Neighbor Discovery CA BWG
9.3.1 Video - IPv6 Neighbor Discovery
If your network is using the IPv6 communications protocol, the Neighbor Discovery protocol, or ND, is what you need to match IPv6
addresses to MAC addresses. This topic explains how ND works.
Click Play in the figure to view a demonstration of IPv6 Neighbor Discovery.
Video — IPv6 Neighbor Discovery
This video will explain the process of how IPv6 performs address resolution
using ICMPv6 neighbor solicitation and neighbor advertisement messages.


## Bagian 46
<!-- 2026-12-13 18:37:43 -->

=< 9.3.2 IPv6 Neighbor Discovery Messages CA SW |/@

9.3.2 IPv6 Neighbor Discovery Messages
IPv6 Neighbor Discovery protocol is sometimes referred to as ND or NDP. In this course, we will refer to it as ND. ND provides address
resolution, router discovery, and redirection services for IPv6 using ICMPv6. ICMPv6 ND uses five ICMPv6 messages to perform these
services:

+ Neighbor Solicitation messages

+ Neighbor Advertisement messages

+ Router Solicitation messages

« Router Advertisement messages

+ Redirect Message
Neighbor Solicitation and Neighbor Advertisement messages are used for device-to-device messaging such as address resolution
(similar to ARP for IPv4). Devices include both host computers and routers.

2001:db8:acad:1::/64
> — MM
- . —— - .
LJ Pet, ily —f 11 =
Device-to-Device


## Bagian 47
<!-- 2026-12-13 18:37:47 -->

=< 9.3.2 IPv6 Neighbor Discovery Messages CA SW |/@
+ NeIy MUD GUNLKaUUH cod aySd
+ Neighbor Advertisement messages
+ Router Solicitation messages
« Router Advertisement messages
+ Redirect Message
Neighbor Solicitation and Neighbor Advertisement messages are used for device-to-device messaging such as address resolution
(similar to ARP for IPv4). Devices include both host computers and routers.
= = = an
2001:db8:acad:1::/64
ad Device-to-Device
Messaging
Router Solicitation and Router Advertisement messages are for messaging between devices and routers. Typically router discovery is
used for dynamic address allocation and stateless address autoconfiguration (SLAAC).
2001:db8:acad:1::/64
—_ _ y~ w


## Bagian 48
<!-- 2026-12-13 18:37:51 -->

=< 9.3.2 IPv6 Neighbor Discovery Messages CA SW |/@
Router Solicitation and Router Advertisement messages are for messaging between devices and routers. Typically router discovery is
used for dynamic address allocation and stateless address autoconfiguration (SLAAC).
= = = an
2001:db8:acad:1::/64
Device-Router

Messaging
Note: The fifth ICMPv6 ND message is a redirect message which is used for better next-hop selection. This is beyond the scope of this
course.
IPv6 ND is defined in the IETF RFC 4861.


## Bagian 49
<!-- 2026-12-13 18:37:55 -->

=< 9.3.3 IPv6 Neighbor Discovery - Address Resolution CA SW |/@
9.3.3 IPv6 Neighbor Discovery - Address Resolution
Much like ARP for IPv4, IPv6 devices use IPv6 ND to determine the MAC address of a device that has a a known IPv6 address.
ICMPV6 Neighbor Solicitation and Neighbor Advertisement messages are used for MAC address resolution. This is similar to ARP
Requests and ARP Replies used by ARP for IPv4. For example, assume PC1 wants to ping PC2 at IPv6 address 2001:db8:acad::11. To
determine the MAC address for the known IPv6 address, PC1 sends an ICMPv6 Neighbor Solicitation message as illustrated in the figure.
2001:db8:acad:1::/64
. .


## Bagian 50
<!-- 2026-12-13 18:38:00 -->

=< 9.3.3 IPv6 Neighbor Discovery - Address Resolution CA SW |/@
2001:db8:acad:1::/64
“ a
ICMPv6 Neighbor Advertisement Message
"Hey 2001:db8:acad:1::10, | am 2001:db8:acad:1::11 and
my MAC address is f8-94-c3-e4-c5-0A."
ICMPv6 Neighbor Solicitation messages are sent using special Ethernet and IPv6 multicast addresses. This allows the Ethernet NIC of the
receiving device to determine whether the Neighbor Solicitation message is for itself without having to send it to the operating system for
processing.
PC2 replies to the request with an ICMPv6 Neighbor Advertisement message which includes its MAC address.


## Bagian 51
<!-- 2026-12-13 18:38:09 -->

IR ALAMI NY
Packet Tracer - IPv6 Neighbor Discovery
Addressing Table
Device Interface IPv6 Address / Prefix Default Gateway
RTA G0/0/0 2001:db8:acad:1::1/64
GO/0/1 2001:db8:acad:2::1/64
PCA1 2001:db8:acad:1::a/64 fe80::1
PCB1 2001:db8:acad:2::a/64 fe80::1
Objectives
Part 1: IPv6 Neighbor Discovery Local Network
Part 2: IPv6 Neighbor Discovery Remote Network
Background

For a device to communicate with another device, the MAC address of the destination must be known. With

IPv6, a process called Neighbor Discovery using NDP or ND protocol is responsible for determining the

destination MAC address. You will gather PDU information in simulation mode to better understand the

process. There is no Packet Tracer scoring for this activity.
Instructions
Part 1: IPv6 Neighbor Discovery Local Network

In this part, you will obtain the MAC address of a destination device on the same network.
Step 1: Check the router for any neighbors that it discovered.

a. Click the RTA Router. Select the CLI tab and issue the command show ipv6 neighbors from the
privileged EXEC mode. If there are any entries displayed, remove them using the command clear ipv6
neighbors.

b. Click PCA1, select the Desktop tab and click the Command Prompt icon.

Step 2: Switch to Simulation Mode to capture events.
a. Click the Simulation button in the lower right corner of the Packet Tracer Topology window.


## Bagian 52
<!-- 2026-12-13 18:38:17 -->

=< 9.3.5 Check Your Understanding - Neighbor Discovery CA BN @®
h 4 | } | 1 4 hd
| It | , ary "8, 1 2 wre $ “aa
, 3 |
V/ 1g bd e . { \
<B >
Question 1
Which two ICMPv6 messages are used in SLAAC?
0 Neighbor solicitation
CO) Router advertisement
OO Router solicitation
0 Neighbor advertisement
1 of 3 Questions
Skip All Skip Question Submit


## Bagian 53
<!-- 2026-12-13 18:38:34 -->

=< 9.3.5 Check Your Understanding - Neighbor Discovery CA BN @®
h 4 | | | 1 4 »
} ‘ It | . ary "8, o wry $ “aa
1 fi | ‘ q . ? 4 a | |
< fa] B >
Question 2
Which two ICMPv6 messages are used in to determine the MAC address of a known IPv6 address?
OO ___ Neighbor advertisement
0 Neighbor solicitation
0 Router solicitation
O Router advertisement
2 of 3 Questions
Skip All Skip Question Submit


## Bagian 54
<!-- 2026-12-13 18:38:57 -->

=< 9.3.5 Check Your Understanding - Neighbor Discovery CA BN @®
4 | ; | 1 4 "
} ‘ It | . ary "8, o wry $ “aa
V/ 1g bd ? 4 . { \
«aa B >
Question 3
To what type of address are ICMPv6 neighbor solicitation messages sent?
© _ Broadcast
© _ Multicast
© _ Unicast
3 of 3 Questions
Skip All Skip Question Submit


## Bagian 55
<!-- 2026-12-13 18:39:13 -->

=< 9.3.5 Check Your Understanding - Neighbor Discovery CA SW |/@
a |
< {ar} fe) (co) TE >
You have scored 100%.
Congratulations, you have passed the exam.

