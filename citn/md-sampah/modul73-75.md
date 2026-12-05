
## Bagian 1
<!-- 2026-12-05 22:31:37 -->

7.3.1 Switch Fundamentals
Now that you know all about Ethernet MAC addresses, it is time to talk about how a switch uses these addresses to forward (or discard)
frames to other devices on a network. If a switch just forwarded every frame it received out all ports, your network would be so
congested that it would probably come to a complete halt.
A Layer 2 Ethernet switch uses Layer 2 MAC addresses to make forwarding decisions. It is completely unaware of the data (protocol)
being carried in the data portion of the frame, such as an IPv4 packet, an ARP message, or an IPv6 ND packet. The switch makes its
forwarding decisions based solely on the Layer 2 Ethernet MAC addresses.
An Ethernet switch examines its MAC address table to make a forwarding decision for each frame, unlike legacy Ethernet hubs that
repeat bits out all ports except the incoming port. In the figure, the four-port switch was just powered on. The table shows the MAC
Address Table which has not yet learned the MAC addresses for the four attached PCs.
Note: MAC addresses are shortened throughout this topic for demonstration purposes.

MAC Address Table

Port MAC Address


## Bagian 2
<!-- 2026-12-05 22:31:40 -->

Note: MAC addresses are shortened throughout this topic for demonstration purposes.
MAC Address Table
1 2 3 4
A B Cc D
ry 5 Pj F
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
The switch MAC address table is empty.

Note: The MAC address table is sometimes referred to as a content addressable memory (CAM) table. While the term CAM table is fairly
common, for the purposes of this course, we will refer to it as a MAC address table.


## Bagian 3
<!-- 2026-12-05 22:31:48 -->

7.3.2 Switch Learning and Forwarding
The switch dynamically builds the MAC address table by examining the source MAC address of the frames received on a port. The switch
forwards frames by searching for a match between the destination MAC address in the frame and an entry in the MAC address table.
Click the Learn and Forward buttons for an illustration and explanation of this process.
Learn Forward
Examine the Source MAC Address
Every frame that enters a switch is checked for new information to learn. It does this by examining the source MAC address of the
frame and the port number where the frame entered the switch. If the source MAC address does not exist, it is added to the table
along with the incoming port number. If the source MAC address does exist, the switch updates the refresh timer for that entry in the
table. By default, most Ethernet switches keep an entry in the table for 5 minutes.
In the figure for example, PC-A is sending an Ethernet frame to PC-D. The table shows the switch adds the MAC address for PC-A
to the MAC Address Table.
Note: If the source MAC address does exist in the table but on a different port, the switch treats this as a new entry. The entry is
replaced using the same MAC address but with the more current port number.


## Bagian 4
<!-- 2026-12-05 22:31:53 -->

to the MAU Adaress lable.
Note: If the source MAC address does exist in the table but on a different port, the switch treats this as a new entry. The entry is
replaced using the same MAC address but with the more current port number.
ress Table
ress
1 00-0A
1 2 3 4
A B Cc D
2 ao ” ”
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
Destination MAC Source MAC
|
1. PC-A sends an Ethernet frame.
2. The switch adds the port number and MAC address for PC-A to the MAC Address Table.


## Bagian 5
<!-- 2026-12-05 22:31:58 -->

Click the Learn and Forward buttons for an illustration and explanation of this process.
Learn Forward
Find the Destination MAC Address
If the destination MAC address is a unicast address, the switch will look for a match between the destination MAC address of the
frame and an entry in its MAC address table. If the destination MAC address is in the table, it will forward the frame out the specified
port. If the destination MAC address is not in the table, the switch will forward the frame out all ports except the incoming port. This
is called an unknown unicast.
As shown in the figure, the switch does not have the destination MAC address in its table for PC-D, so it sends the frame out all
ports except port 1.
Note: If the destination MAC address is a broadcast or a multicast, the frame is also flooded out all ports except the incoming port.

MAC Address Table

Port JMAC Address

1 00-0A

1 2 3 4


## Bagian 6
<!-- 2026-12-05 22:32:01 -->

ress table
rt ress |
1 00-0A
1 2 3 4
A B Cc D
= » a »
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
Destination MAC Source MAC
L = |
1. The destination MAC address is not in the table.
2. The switch forwards the frame out all other ports.
a PS Cee ne LX...


## Bagian 7
<!-- 2026-12-05 22:32:07 -->

7.3.3 Filtering Frames
As a switch receives frames from different devices, it is able to populate its MAC address table by examining the source MAC address of
every frame. When the MAC address table of the switch contains the destination MAC address, it is able to filter the frame and forward
out a single port.
Click each button for an illustration and explanation of how a switch filters frames.
PC-D to Switch Switch to PC-A PC-A to Switch to PC-D
In the figure, PC-D is replying back to PC-A. The switch sees the MAC address of PC-D in the incoming frame on port 4. The switch
then puts the MAC address of PC-D into the MAC Address Table associated with port 4.
MAC Address Table
Port (MAC Address —
1 00-0A
4 00-0D
1 2 3 4


## Bagian 8
<!-- 2026-12-05 22:32:10 -->

Click each button for an illustration and explanation of how a switch filters frames.
PC-D to Switch Switch to PC-A PC-A to Switch to PC-D
In the figure, PC-D is replying back to PC-A. The switch sees the MAC address of PC-D in the incoming frame on port 4. The switch
then puts the MAC address of PC-D into the MAC Address Table associated with port 4.
MAC Address Table
Port {MAC Address
1 00-0A
4 00-0D
1 2 3 4
A B c D
r » » r
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
ss
The switch adds the port number and MAC address for PC-D to its MAC address table.


## Bagian 9
<!-- 2026-12-05 22:32:15 -->

Click each button for an illustration and explanation of how a switch filters frames.
PC-D to Switch Switch to PC-A PC-A to Switch to PC-D
Next, because the switch has destination MAC address for PC-A in the MAC Address Table, it will send the frame only out port 1, as
shown in the figure.
MAC Address Table
Port {MAC Address
1 00-0A
4 00-0D
1 2 3 4
2» Pj 7) .
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
=
1. The switch has a MAC address entry for the destination.
2. The switch filters the frame, sending it only out port 1.


## Bagian 10
<!-- 2026-12-05 22:32:20 -->

Click each button for an illustration and explanation of how a switch filters frames.
PC-D to Switch Switch to PC-A PC-A to Switch to PC-D
Next, PC-A sends another frame to PC-D, as shown in the figure. The MAC address table already contains the MAC address for PC-
A; therefore, the five-minute refresh timer for that entry is reset. Next, because the switch table contains the destination MAC
address for PC-D, it sends the frame only out port 4.
MAC Address Table
Port (MAC Address
1 00-0A
4 00-0D
— 2 3 4
2» Pj 7) .
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
—
1. The switch receives another frame from PC-A and refreshes the timer for the MAC address entry for port 1.


## Bagian 11
<!-- 2026-12-05 22:32:23 -->

address for PC-D, it sends the frame only out port 4.
ress Table
ress
1 00-0A
4 00-0D
1 2 3 4
7 Ai - Ta — _—_
LN i}
A B Cc D
L) 2 . .
MAC MAC MAC MAC
00-0A 00-0B 00-0C 00-0D
| om
1. The switch receives another frame from PC-A and refreshes the timer for the MAC address entry for port 1.
2. The switch has a recent entry for the destination MAC address and filters the frame, forwarding it only out port 4.


## Bagian 12
<!-- 2026-12-05 22:32:26 -->

7.3.4 Video - MAC Address Tables on Connected Switches
A switch can have multiple MAC addresses associated with a single port. This is common when the switch is connected to another
switch. The switch will have a separate MAC address table entry for each frame received with a different source MAC address.
Click Play in the figure to view a demonstration of how two connected switches build MAC address tables.
Video - MAC Address Tables on Connected Switches
This video will cover the following:
+ How switches build MAC address tables
- How switches forward frames oO content of their MAC address
tables


## Bagian 13
<!-- 2026-12-05 22:33:18 -->

7.3.4 Video - MAC Address Tables on Connected Switches
A switch can have multiple MAC addresses associated with a single port. This is common when the switch is connected to another
switch. The switch will have a separate MAC address table entry for each frame received with a different source MAC address.
Click Play in the figure to view a demonstration of how two connected switches build MAC address tables.
S1 MAC Address Table S2 MAC Address Table
Port MAC Address Port MAC Address Ihtomot
1 00-0A
S1 1 rs 3 4 $2 1 2 3 4 4 Router
oe oe oe ee — » II M2
MAC
00-0D
MAC MAC MAC
00-0A 00-0B 00-0C
Destination MAC Source MAC
00-0B 00-0A Type Data FCS


## Bagian 14
<!-- 2026-12-05 22:35:41 -->

7.3.5 Video - Sending the Frame to the Default Gateway
When a device has an IP address that is on a remote network, the Ethernet frame cannot be sent directly to the destination device.
Instead, the Ethernet frame is sent to the MAC address of the default gateway, the router.
Click Play in the figure to view a demonstration of how PC-A communicates with its default gateway.
Note: In the video, the IP packet that is sent from PC-A to a destination on a remote network has a source IP address of PC-A and a
destination IP address of the remote host. The returning IP packet will have the source IP address of remote host and the destination IP
address will be that of PC-A.
Video - Send a Frame to the Default Gateway
This video will cover the following.
- What a switch does when the destination MAC address is not listed
in the switch’s MAC address t
* What a switch does when th MAC address is not listed in
the switch’s MAG address ta


## Bagian 15
<!-- 2026-12-05 22:36:16 -->

destination IP address of the remote host. The returning IP packet will have the source IP address of remote host and the destination IP
address will be that of PC-A.
S1 MAC Address Table S2 MAC Address Table
Port MAC Address Port MAC Address
1 00-0A 1 00-0A
3 00-0B
Internet
S1 1 2 3 4 S21 2 3 4 1 Router
EHH SH ZHHe& IN M2
MAC
00-0D
MAC MAC MAC
00-0A 00-0B 00-0C
: : Data
Pectinatan MAC Ba Sa Type Destination IP addressona FCS
J0- = remote network —
6 4) Vl 0:20 2:57 AB
Transcript
Follow along using the transcript.
Pe


## Bagian 16
<!-- 2026-12-05 22:38:53 -->

7.3.6 Activity - Switch It!
Determine how the switch forwards a frame based on the source MAC address, the destination MAC address, and information in the
switch MAC table. Answer the guestions using the information provided.

Frame

_ = Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 Fal0 Fall Fal2
Preamble Destination Source Type/Length Frame  Endof
MAC MAC Frame —e— |
oD oE won 2 ‘ . 5 { “ on 2
0A 0B oc oD Im
MAC Table INI
. a (4 La =
Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 FalO Fall Fal2
OA OB oD OF . |
g =
» 7)

Ouestion 1 - Where will the switch forward the frame?

OFa1 OFa2 OFa3 OFa4 OFaS5 OFa6 (Fa7 UFa8 (Fad OFa10 (Fall U)Fa12

Question 2 - When the switch forwards the frame, which statement(s) are true?

©) Switch adds the source MAC address which is currently not in the MAC address table.

©) Frame is a broadcast frame and will be forwarded to all ports.


## Bagian 17
<!-- 2026-12-05 22:39:22 -->

Frame
— <- Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 Fal0 Fall Fal2
Preamble Destination Source Type/Length Frame  Endof |
MAC MAC Frame Ta
op oE mon 2 ‘ . 5 | » on 2
0A 0B oc oD r
MAC Table INI
. a (4 . ope
Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 FalO Fall Fal2
OA 0B oD OF . |
9g =
ri 5
Ouestion 1 - Where will the switch forward the frame?
OFa1 OFa2 OFa3 OFa4 OFaS5 OFa6 (Fa7 UFa8 (Fad OFa10 (Fall U)Fa12
Question 2 - When the switch forwards the frame, which statement(s) are true?
©) Switch adds the source MAC address which is currently not in the MAC address table.
(©) Frame is a broadcast frame and will be forwarded to all ports.
(0) Frame is a unicast frame and will be sent to specific port only.
© Frame is a unicast frame and will be flooded to all ports.
© Frame is a unicast frame but it will be dropped at the switch.


## Bagian 18
<!-- 2026-12-05 22:39:55 -->

Frame
— <- Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 Fal0 Fall Fal2
Preamble Destination Source Type/Length Frame  Endof |
MAC MAC Frame Ta
op oE mon 2 ‘ . 5 { » on 2
0A 0B oc oD r
MAC Table INI
. a (4 . ope
Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 FalO Fall Fal2
OA 0B oD OF . |
9g =
ri 5
Ouestion 1 - Where will the switch forward the frame?
Fal OFa2 MFa3 ()Fa4 MFa5 ( Fa6 MFa7 (Fa8 MFa9 (JFa10 () Fall ()Fa12
Question 2 - When the switch forwards the frame, which statement(s) are true?
Switch adds the source MAC address which is currently not in the MAC address table.
O Frame is a broadcast frame and will be forwarded to all ports.
( Frame is a unicast frame and will be sent to specific port only.
(0) Frame is a unicast frame and will be flooded to all ports.
(© Frame is a unicast frame but it will be dropped at the switch.


## Bagian 19
<!-- 2026-12-05 22:40:33 -->

Frame
— <- Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 Fal0 Fall Fal2
Preamble Destination Source Type/Length Frame  Endof
MAC MAC Frame Ta
oc OA mone 2 ‘ . 5 { » on 2
0A 0B oc oD inn
MAC Table IN
. a (4 ao —
Fal Fa2 Fa3 Fa4 Fa5 Fa6 Fa7 Fa8 Fa9 FalO Fall Fal2
oc oD
0E OF
ri 5
Ouestion 1 - Where will the switch forward the frame?
OFa1 OFa2 OFa3 OFa4 OFaS5 OFa6 (Fa7 UFa8 (Fad OFa10 (Fall U)Fa12
Question 2 - When the switch forwards the frame, which statement(s) are true?
©) Switch adds the source MAC address which is currently not in the MAC address table.
(©) Frame is a broadcast frame and will be forwarded to all ports.
(0) Frame is a unicast frame and will be sent to specific port only.
(© Frame is a unicast frame and will be flooded to all ports.
© Frame is a unicast frame but it will be dropped at the switch.


## Bagian 20
<!-- 2026-12-05 22:40:51 -->

Incorrect
In question 1, the port(s) that you selected is(are) not correct.


## Bagian 21
<!-- 2026-12-05 22:41:01 -->

1 si | 1 a L 1 . si
i vo it: yt a 4
' , A
lt 4 1g acy "8, o . . ag
) ie) f 1g , e b 4 4 La en 1 4
; fj. ai © . ae 6 S
7.3.7 Lab - View the Switch MAC Address Table
In this lab, you will complete the following objectives:
- Part 1: Build and Configure the Network
- Part 2: Examine the Switch MAC Address Table
B View the Switch MAC Address Table


## Bagian 22
<!-- 2026-12-05 22:41:19 -->

7.4.1 Frame Forwarding Methods on Cisco Switches
As you learned in the previous topic, switches use their MAC address tables to determine which port to use to forward frames. With
Cisco switches, there are actually two frame forwarding methods and there are good reasons to use one instead of the other, depending
on the situation.
Switches use one of the following forwarding methods for switching data between network ports:
- Store-and-forward switching - This frame forwarding method receives the entire frame and computes the CRC. CRC uses a
mathematical formula, based on the number of bits (1s) in the frame, to determine whether the received frame has an error. If the
CRC is valid, the switch looks up the destination address, which determines the outgoing interface. Then the frame is forwarded out
of the correct port.
- Cut-through switching - This frame forwarding method forwards the frame before it is entirely received. At a minimum, the
destination address of the frame must be read before the frame can be forwarded.
A big advantage of store-and-forward switching is that it determines if a frame has errors before propagating the frame. When an error is
detected in a frame, the switch discards the frame. Discarding frames with errors reduces the amount of bandwidth consumed by corrupt
data. Store-and-forward switching is required for quality of service (QoS) analysis on converged networks where frame classification for
traffic prioritization is necessary. For example, voice over IP (VoIP) data streams need to have priority over web-browsing traffic.
Click Play in the animation for a demonstration of the store-and-forward process.


## Bagian 23
<!-- 2026-12-05 22:41:50 -->

7.4.2 Cut-Through Switching
In cut-through switching, the switch acts upon the data as soon as it is received, even if the transmission is not complete. The switch
buffers just enough of the frame to read the destination MAC address so that it can determine to which port it should forward out the
data. The destination MAC address is located in the first 6 bytes of the frame following the preamble. The switch looks up the destination
MAC address in its switching table, determines the outgoing interface port, and forwards the frame onto its destination through the
designated switch port. The switch does not perform any error checking on the frame.
Click Play in the animation for a demonstration of the cut-through switching process.

os

Source Destination


## Bagian 24
<!-- 2026-12-05 22:42:04 -->

r >) eee
There are two variants of cut-through switching:

- Fast-forward switching - Fast-forward switching offers the lowest level of latency. Fast-forward switching immediately forwards a
packet after reading the destination address. Because fast-forward switching starts forwarding before the entire packet has been
received, there may be times when packets are relayed with errors. This occurs infrequently, and the destination NIC discards the
faulty packet upon receipt. In fast-forward mode, latency is measured from the first bit received to the first bit transmitted. Fast-
forward switching is the typical cut-through method of switching.

- Fragment-free switching - In fragment-free switching, the switch stores the first 64 bytes of the frame before forwarding.
Fragment-free switching can be viewed as a compromise between store-and-forward switching and fast-forward switching. The
reason fragment-free switching stores only the first 64 bytes of the frame is that most network errors and collisions occur during the
first 64 bytes. Fragment-free switching tries to enhance fast-forward switching by performing a small error check on the first 64
bytes of the frame to ensure that a collision has not occurred before forwarding the frame. Fragment-free switching is a
compromise between the high latency and high integrity of store-and-forward switching, and the low latency and reduced integrity
of fast-forward switching.

Some switches are configured to perform cut-through switching on a per-port basis until a user-defined error threshold is reached, and
then they automatically change to store-and-forward. When the error rate falls below the threshold, the port automatically changes back
to cut-through switching.


## Bagian 25
<!-- 2026-12-05 22:42:10 -->

7.4.3 Memory Buffering on Switches
An Ethernet switch may use a buffering technigue to store frames before forwarding them. Buffering may also be used when the
destination port is busy because of congestion. The switch stores the frame until it can be transmitted.
As shown in the table, there are two methods of memory buffering:
Memory Buffering Methods
Method Description
. Frames are stored in queues that are linked to specific incoming and outgoing ports.
- A frame is transmitted to the outgoing port only when all the frames ahead in the queue have been
Port-based successfully transmitted.
memory - Itis possible for a single frame to delay the transmission of all the frames in memory because of a busy
destination port.
+ This delay occurs even if the other frames could be transmitted to open destination ports.
- Deposits all frames into a common memory buffer shared by all switch ports and the amount of buffer
Shared memory required by a port is dynamically allocated.
memory + The frames in the buffer are dynamically linked to the destination port enabling a packet to be received on


## Bagian 26
<!-- 2026-12-05 22:42:57 -->

Memory Buffering Methods
Method Description
. Frames are stored in queues that are linked to specific incoming and outgoing ports.
- A frame is transmitted to the outgoing port only when all the frames ahead in the queue have been
Port-based successfully transmitted.
memory - Itis possible for a single frame to delay the transmission of all the frames in memory because of a busy
destination port.
+ This delay occurs even if the other frames could be transmitted to open destination ports.
- Deposits all frames into a common memory buffer shared by all switch ports and the amount of buffer
Shared memory required by a port is dynamically allocated.
memory + The frames in the buffer are dynamically linked to the destination port enabling a packet to be received on
one port and then transmitted on another port, without moving it to a different queue.
Shared memory buffering also results in the ability to store larger frames with potentially fewer dropped frames. This is important with
asymmetric switching which allows for different data rates on different ports such as when connecting a server to a 10 Gbps switch port
and PCs to 1 Gbps ports.


## Bagian 27
<!-- 2026-12-05 22:43:01 -->

7.4.4 Duplex and Speed Settings
Two of the most basic settings on a switch are the bandwidth (sometimes referred to as “speed”) and duplex settings for each individual
switch port. It is critical that the duplex and bandwidth settings match between the switch port and the connected devices, such as a
computer or another switch.
There are two types of duplex settings used for communications on an Ethernet network:
- Full-duplex - Both ends of the connection can send and receive simultaneously.
- Half-duplex - Only one end of the connection can send at a time.
Autonegotiation is an optional function found on most Ethernet switches and NICs. It enables two devices to automatically negotiate the
best speed and duplex capabilities. Full-duplex is chosen if both devices have the capability along with their highest common bandwidth.
In the figure, the Ethernet NIC for PC-A can operate in full-duplex or half-duplex, and in 10 Mbps or 100 Mbps.
PCA Port 1 ——
Sa $2
a
| Di salam es | Aiitannnntintinn ee | Niinley


## Bagian 28
<!-- 2026-12-05 22:43:18 -->

best speed and duplex capabilities. Full-duplex is chosen if both devices have the capability along with their highest common bandwidth.
In the figure, the Ethernet NIC for PC-A can operate in full-duplex or half-duplex, and in 10 Mbps or 100 Mbps.
J Port 1 =f
a
Duplex Autonegotiation Duplex
Full Full
|
1000 Mbps Speed
Speed Autonegotiation
100 Mbps 100 Mbps


## Bagian 29
<!-- 2026-12-05 22:43:25 -->

Speed Autonegotiation
100 Mbps 100 Mbps
www wu
Le [oe
PC-A is connected to switch S2 on port 1, which can operate in full-duplex or half-duplex, and in 10 Mbps, 100 Mbps or 1000 Mbps (1 Gbps). If both devices are
using autonegotiation, the operating mode will be full-duplex and 100 Mbps.
Note: Most Cisco switches and Ethernet NICs default to autonegotiation for speed and duplex. Gigabit Ethernet ports only operate in full-
duplex.
Duplex mismatch is one of the most common causes of performance issues on 10/100 Mbps Ethernet links. It occurs when one port on
the link operates at half-duplex while the other port operates at full-duplex, as shown in the figure.
‘ I'm half-duplex so | can only send when the link is clear
I'm full-duplex so | can send 1 ng
but | am also getting a lot of collisions!
whenever | want.
Full-duplex Half-duplex


## Bagian 30
<!-- 2026-12-05 22:43:28 -->

the link operates at half-duplex while the other port operates at full-duplex, as shown in the figure.

‘ I'm half-duplex so | can only send when the link is clear

I'm full-duplex so | can send 1 ng

but | am also getting a lot of collisions!
whenever | want.
Full-duplex Half-duplex
S2 will continually experience collisions because S1 keeps sending frames any time it has something to send.
Duplex mismatch occurs when one or both ports on a link are reset, and the autonegotiation process does not result in both link partners
having the same configuration. It also can occur when users reconfigure one side of a link and forget to reconfigure the other. Both sides
of a link should have autonegotiation on, or both sides should have it off. Best practice is to configure both Ethernet switch ports as full-
duplex.
SC a man OO OEE aa»


## Bagian 31
<!-- 2026-12-05 22:43:33 -->

7.4.5 Auto-MDIX
Connections between devices once reguired the use of either a crossover or straight-through cable. The type of cable reguired
depended on the type of interconnecting devices.
For example, the figure identifies the correct cable type reguired to interconnect switch-to-switch, switch-to-router, switch-to-host, or
router-to-host devices. A crossover cable is used when connecting like devices, and a straight-through cable is used for connecting
unlike devices.
Note: A direct connection between a router and a host reguires a cross-over connection.
Crossover cable
tt ntt ee @ tt ai
=] Straight-through cable J


## Bagian 32
<!-- 2026-12-05 22:43:42 -->

Crossover cable
tt ntt ee @ tt ai
=] Straight-through cable J
— Straight-through cable =
a
Crossover cable
ee eee ee eee eee ee 2 2 22 2 S&S & =
“
Most switch devices now support the automatic medium-dependent interface crossover (auto-MDIX) feature. When enabled, the switch
autamatianih:s datante tha tuan af ashlin attachad ta tha nart and Nana, tha intarfanac ancnardinah: Tharafara inii aan uen nithar a


## Bagian 33
<!-- 2026-12-05 22:43:45 -->

LI 50.
Crossover cable
IU II LL 2 2 22 2 S&S & =
“
Most switch devices now support the automatic medium-dependent interface crossover (auto-MDIX) feature. When enabled, the switch
automatically detects the type of cable attached to the port and configures the interfaces accordingly. Therefore, you can use either a
crossover or a straight-through cable for connections to a copper 10/100/1000 port on the switch, regardless of the type of device on
the other end of the connection.
The auto-MDIX feature is enabled by default on switches running Cisco IOS Release 12.2(18)SE or later. However, the feature could be
disabled. For this reason, you should always use the correct cable type and not rely on the auto-MDIX feature. Auto-MDIX can be re-
enabled using the mdix auto interface configuration command.
| T) A “ , °& : 8
, ~ d we » 5 > 4 ”
1 . ,
f0 j3 Wa « < ta) ai f ,


## Bagian 34
<!-- 2026-12-05 22:43:52 -->

7.4.6 Check Your Understanding - Switch Speeds and Forwarding Methods
@ Instructions:
+ The exam consists of 1 questions and 70% is required to pass.
+ You have unlimited attempts to pass the exam.
« You have no time limit per attempt to pass the exam.


## Bagian 35
<!-- 2026-12-05 22:43:59 -->

- ” = Oe
OD ME Saree” el hh. Cl
< & >

Question 1
What are two methods for switching data between ports on a switch? (Choose two.)

oO Store-and-restore switching

OO  Cut-off switching

oO Store-and-forward switching

oO Store-and-supply switching

0 Cut-through switching

1 of 1 Questions
Skip All Skip Question Submit


## Bagian 36
<!-- 2026-12-05 22:44:21 -->

” = ee
OD ME Saree” el hh. Cl
< @ >
Question 1
What are two methods for switching data between ports on a switch? (Choose two.)
oO Store-and-restore switching
oO Cut-off switching
oO Store-and-forward switching
oO Store-and-supply switching
| mM Cut-through switching ,
1 of 1 Questions
Skip All Skip Question Submit


## Bagian 37
<!-- 2026-12-05 22:44:26 -->

Kw 0D 2 SAM ae" el hE. lL
Klan) Men >
100%

You have scored 100%.

Congratulations, you have passed the exam.


## Bagian 38
<!-- 2026-12-05 22:44:32 -->

7.5.1 What did I learn in this module?

Ethernet Frame

Ethernet operates in the data link layer and the physical layer. Ethernet standards define both the Layer 2 protocols and the Layer 1
technologies. Ethernet uses the LLC and MAC sublayers of the data link layer to operate. Data encapsulation includes the following:
Ethernet frame, Ethernet addressing, and Ethernet error detection. Ethernet LANs use switches that operate in full-duplex. The Ethernet
frame fields are: preamble and start frame delimiter, destination MAC address, source MAC address, EtherType, data, and FCS.
Ethernet MAC Address

Binary number system uses the digits 0 and 1. Decimal uses 0 through 9. Hexadecimal uses 0 through 9 and the letters A through F. The
MAC address is used to identify the physical source and destination devices (NICs) on the local network segment. MAC addressing
provides a method for device identification at the data link layer of the OSI model. An Ethernet MAC address is a 48-bit address
expressed using 12 hexadecimal digits, or 6 bytes. An Ethernet MAC address consists of a 6 hexadecimal vendor OUI code followed by a
6 hexadecimal vendor assigned value. When a device is forwarding a message to an Ethernet network, the Ethernet header includes the
source and destination MAC addresses. In Ethernet, different MAC addresses are used for Layer 2 unicast, broadcast, and multicast
communications.

The MAC Address Table

A Layer 2 Ethernet switch makes its forwarding decisions based solely on the Layer 2 Ethernet MAC addresses. The switch dynamically
builds the MAC address table by examining the source MAC address of the frames received on a port. The switch forwards frames by
searching for a match between the destination MAC address in the frame and an entry in the MAC address table. As a switch receives
framoc fram diffarant davirac it ic ahla ta naniulate ite MAC addrace tahla hu avamininn the enurcea MAC addrace af avan: frama Whan


## Bagian 39
<!-- 2026-12-05 22:44:36 -->

expressed using 12 hexadecimal digits, or 6 bytes. An Ethernet MAC address consists of a 6 hexadecimal vendor OUI code followed by a
6 hexadecimal vendor assigned value. When a device is forwarding a message to an Ethernet network, the Ethernet header includes the
source and destination MAC addresses. In Ethernet, different MAC addresses are used for Layer 2 unicast, broadcast, and multicast
communications.
The MAC Address Table
A Layer 2 Ethernet switch makes its forwarding decisions based solely on the Layer 2 Ethernet MAC addresses. The switch dynamically
builds the MAC address table by examining the source MAC address of the frames received on a port. The switch forwards frames by
searching for a match between the destination MAC address in the frame and an entry in the MAC address table. As a switch receives
frames from different devices, it is able to populate its MAC address table by examining the source MAC address of every frame. When
the MAC address table of the switch contains the destination MAC address, it is able to filter the frame and forward out a single port.
Switch Speeds and Forwarding Methods
Switches use one of the following forwarding methods for switching data between network ports: store-and-forward switching or cut-
through switching. Two variants of cut-through switching are fast-forward and fragment-free. Two methods of memory buffering are
port-based memory and shared memory. There are two types of duplex settings used for communications on an Ethernet network: full-
duplex and half-duplex. Autonegotiation is an optional function found on most Ethernet switches and NICs. It enables two devices to
automatically negotiate the best speed and duplex capabilities. Full-duplex is chosen if both devices have the capability along with their
highest common bandwidth. Most switch devices now support the automatic medium-dependent interface crossover (auto-MDIX)
feature. When enabled, the switch automatically detects the type of cable attached to the port and configures the interfaces accordingly.
~ | 7 f A
.@ - . = > 7


## Bagian 40
<!-- 2026-12-05 22:44:42 -->

<a >

Question 1
Which two characteristics describe Ethernet technology? (Choose two.)

oO It typically uses an average of 16 Mbps for data transfer rates.

oO It is supported by IEEE 802.5 standards.

oO It is supported by IEEE 802.3 standards.

oO It uses a ring topology.

oO It uses unique MAC addresses to ensure that data is sent to the appropriate destination.

1 of 14 Questions
Skip All Skip Question Submit


## Bagian 41
<!-- 2026-12-05 22:45:11 -->

< Ia & >

Question 2
What statement describes a characteristic of MAC addresses?

O They have a 32-bit binary value.

O They are added as part of a Layer 3 PDU.

O They are only routable within the private network.

O They must be globally unique.

2 of 14 Questions
Skip All Skip Question Submit


## Bagian 42
<!-- 2026-12-05 22:45:49 -->

< Ia) fo & >

Question 3
What is the special value assigned to the first 24 bits of a multicast MAC address transporting an IPv4 packet?

O FF-00-5E

O 01-5E-00

© | FF-FF-FF

©  01-00-5E

3 of 14 Questions
Skip All Skip Question Submit


## Bagian 43
<!-- 2026-12-05 22:46:12 -->

< la) (az) (as) Kg >

Question 4
What will a host on an Ethernet network do if it receives a frame with a unicast destination MAC address that does not match its own
MAC address?

O __Itwill remove the frame from the media.

© __Itwill forward the frame to the next host.

© __Itwill discard the frame.

O It will strip off the data-link frame to check the destination IP address.

4 of 14 Questions
Skip All Skip Question Submit


## Bagian 44
<!-- 2026-12-05 22:47:01 -->

€ (ar) (az) (as) aa) (GBI >

Question 5
Which network device makes forwarding decisions based on the destination MAC address that is contained in the frame?

O Repeater

O _ Router

O Switch

OD Hub

5 of 14 Questions
Skip All Skip Question Submit


## Bagian 45
<!-- 2026-12-05 22:47:09 -->

€ (an) (az) (as) (aa) (as) (BB) >

Question 6
Which network device has the primary function to send data to a specific destination based on the information found in the MAC address
table?

0D Hub

O Router

O Switch

OQ Modem

6 of 14 Questions
Skip All Skip Question Submit


## Bagian 46
<!-- 2026-12-05 22:47:54 -->

€ Jar) (az) (as) (aa) (as) {os} >

Question 7
Which function or operation is performed by the LLC sublayer?

O It communicates with upper protocol layers.

O It performs data encapsulation.

O It adds a header and trailer to a packet to form an OSI Layer 2 PDU.

O itis responsible for media access control.

7 of 14 Questions
Skip All Skip Question Submit


## Bagian 47
<!-- 2026-12-05 22:48:30 -->

€ [ar] (az) (as) fasj (as) (ae) (ar) (GB >

Question 8
What happens to runt frames received by a Cisco Ethernet switch?

O The frame is broadcast to all other devices on the same network.

O The frame is returned to the originating network device.

O The frame is sent to the default gateway.

© __ The frame is dropped.

8 of 14 Questions
Skip All Skip Question Submit


## Bagian 48
<!-- 2026-12-05 22:50:18 -->

€ Ja) (az) (aa) (aa) (as) (os) (or) (ee) KI >

Question 9
What addressing information is recorded by a switch to build its MAC address table?

O The source Layer 3 address of outgoing packets

O The destination Layer 3 address of incoming packets

O The destination Layer 2 address of outgoing frames

O The source Layer 2 address of incoming frames

9 of 14 Questions
Skip All Skip Question Submit


## Bagian 49
<!-- 2026-12-05 22:50:28 -->

< fan) (az) (aa) (ae) asi (ae) (ar) (os) (oo) BB »

Ouestion 10
What is auto-MDIX?

O A feature that detects Ethernet cable type

O A feature to automatically determine speed and duplex

O  Atype of Cisco switch

O An Ethernet connector type

10 of 14 Questions
Skip All Skip Question Submit


## Bagian 50
<!-- 2026-12-05 22:50:33 -->

€ lan) (az) (as) (as) (as) (as) (ar) (as) (as) {aro} GM >

Question 11
What type of address is 01-00-5E-0A-00-02?

O An address that reaches a specific group of hosts

O An address that reaches every host inside a local subnet

© _ Anaddress that reaches one specific host

© _ Anaddress that reaches every host in the network

11 of 14 Questions
Skip All Skip Question Submit


## Bagian 51
<!-- 2026-12-05 22:50:44 -->

< (an) (ae) (as) (oa) (ae) (ae) (ar) [ae] (oo) no) feri) »

Ouestion 12
Which statement is true about MAC addresses?

O ANIC only needs a MAC address if connected to a WAN.

O MAC addresses are implemented by software.

O The first three bytes are used by the vendor assigned OUI.

O The ISO is responsible for MAC addresses regulations.

12 of 14 Questions
Skip All Skip Question Submit


## Bagian 52
<!-- 2026-12-05 22:51:02 -->

€ lan) (az (as) (aa [as] [a6] (ar) fan) (as) [aro] (ani) fana) fara >

Question 12
Which statement is true about MAC addresses?

O ANIC only needs a MAC address if connected to a WAN.

O MAC addresses are implemented by software.

© The first three bytes are used by the vendor assigned OUI.

O The ISO is responsible for MAC addresses regulations.

12 of 14 Questions
sina sincunnn (ESD


## Bagian 53
<!-- 2026-12-05 22:51:05 -->

€ fa) {a2} (as) (as) (as) (ae) (an) (as) (as) (ono (ani) fonz| i ?

Ouestion 13
What are the two sizes (minimum and expected maximum) of an Ethernet frame? (Choose two.)

OO 1518 bytes

OO | 1024 bytes

O64 bytes

OO 56 bytes

OO 128 bytes

13 of 14 Questions
Skip All Skip Question Submit


## Bagian 54
<!-- 2026-12-05 22:51:20 -->

€ {ar} {a2} (as) [a4] (as) (as) (ar) (as) (as) foro) (ani) fan2) fana) MI >

Question 14
Which two functions or operations are performed by the MAC sublayer? (Choose two.)

oO It adds control information to network protocol layer data.

oO It is responsible for Media Access Control.

oO It performs the function of NIC driver software.

oO It adds a header and trailer to form an OSI Layer 2 PDU.

oO It handles communication between upper and lower layers.

14 of 14 Questions
Skip All Skip Question Submit


## Bagian 55
<!-- 2026-12-05 22:51:38 -->

€ lan) (az (as) (ae) [as] [a6] (ar) fan) (as) (aro) (ani) fana) fara) fara) Meggie >
You have scored 50%.
You have not passed the exam.
Select Reset to retake the exam. Remember that you can return to the module for reference or to retake the exam at any time.
Review Assessment

