
## Bagian 1
<!-- 2026-12-13 18:07:26 -->

=< 8.4.1 Host Forwarding Decision CA SW |/@
8.4.1 Host Forwarding Decision
With both IPv4 and IPv6, packets are always created at the source host. The source host must be able to direct the packet to the
destination host. To do this, host end devices create their own routing table. This topic discusses how end devices use routing tables.
Another role of the network layer is to direct packets between hosts. A host can send a packet to the following:
+ Itself - A host can ping itself by sending a packet to a special IPv4 address of 127.0.0.1 or an IPv6 address ::1, which is referred to
as the loopback interface. Pinging the loopback interface tests the TCP/IP protocol stack on the host.
+ Local host - This is a destination host that is on the same local network as the sending host. The source and destination hosts
share the same network address.
+ Remote host - This is a destination host on a remote network. The source and destination hosts do not share the same network
address.
The figure illustrates PC1 connecting to a local host on the same network, and to a remote host located on another network.
192.168.10.0/24
=a ee, Remote
| Per) BY — BMI Host |
5 R1
(4
15


## Bagian 2
<!-- 2026-12-13 18:07:36 -->

=< 8.4.1 Host Forwarding Decision CA SW |/@
The figure illustrates PC1 connecting to a local host on the same network, and to a remote host located on another network.
192.168.10.0/24
— a . Remote
| peci BU =— ML Host
P.. R1
(4
15
PC2 |
| r
Local
Host
Whether a packet is destined for a local host or a remote host is determined by the source end device. The source end device
determines whether the destination IP address is on the same network that the source device itself is on. The method of determination
varies by IP version:
+ In IPv4 - The source device uses its own subnet mask along with its own IPv4 address and the destination IPv4 address to make
this determination.
+ In IPv6 - The local router advertises the local network address (prefix) to all devices on the network.
In a home or business network, you may have several wired and wireless devices interconnected together using an intermediary device,
such as a LAN switch or a wireless access point (WAP). This intermediary device provides interconnections between local hosts on the
local network. Local hosts can reach each other and share information without the need for any additional devices. If a host is sending a
packet to a device that is configured with the same IP network as the host device, the packet is simply forwarded out of the host
interface, through the intermediary device, and to the destination device directly.


## Bagian 3
<!-- 2026-12-13 18:07:41 -->

=< 8.4.1 Host Forwarding Decision CA SW |/@
| Avo |
Local
Host
Whether a packet is destined for a local host or a remote host is determined by the source end device. The source end device
determines whether the destination IP address is on the same network that the source device itself is on. The method of determination
varies by IP version:
+ In IPv4 - The source device uses its own subnet mask along with its own IPv4 address and the destination IPv4 address to make
this determination.
+ In IPv6 - The local router advertises the local network address (prefix) to all devices on the network.
In a home or business network, you may have several wired and wireless devices interconnected together using an intermediary device,
such as a LAN switch or a wireless access point (WAP). This intermediary device provides interconnections between local hosts on the
local network. Local hosts can reach each other and share information without the need for any additional devices. If a host is sending a
packet to a device that is configured with the same IP network as the host device, the packet is simply forwarded out of the host
interface, through the intermediary device, and to the destination device directly.
Of course, in most situations we want our devices to be able to connect beyond the local network segment, such as out to other homes,
businesses, and the internet. Devices that are beyond the local network segment are known as remote hosts. When a source device
sends a packet to a remote destination device, then the help of routers and routing is needed. Routing is the process of identifying the
best path to a destination. The router connected to the local network segment is referred to as the default gateway.
5—— . 4 Manna 1 Ng
» LA — Ta (|
J ~ ol A
i / |
f 7 ~
4 |


## Bagian 4
<!-- 2026-12-13 18:07:45 -->

=< 8.4.2 Default Gateway CA! BN  @® 7
—. S1 DY MET 4s! UU mw www www
8.4.2 Default Gateway
The default gateway is the network device (i.e., router or Layer 3 switch) that can route traffic to other networks. If you use the analogy
that a network is like a room, then the default gateway is like a doorway. If you want to get to another room or network you need to find
the doorway.
On a network, a default gateway is usually a router with these features:
+ Ithas a local IP address in the same address range as other hosts on the local network.
+ It can accept data into the local network and forward data out of the local network.
+ It routes traffic to other networks.
A default gateway is required to send traffic outside of the local network. Traffic cannot be forwarded outside the local network if there is
no default gateway, the default gateway address is not configured, or the default gateway is down.
= a aa 5
- * a ws >
J i) %, KATA a . eS ~ Nari k
/ 0 AR = 4 .
L8, a . « 3 8 aki 1 ’
‘ + * -
| > - . : 5
| os! - "3 :


## Bagian 5
<!-- 2026-12-13 18:07:50 -->

=< 8.4.3 A Host Routes to the Default Gateway CA SW |/@
8.4.3 A Host Routes to the Default Gateway
A host routing table will typically include a default gateway. In IPv4, the host receives the IPv4 address of the default gateway either
dynamically from Dynamic Host Configuration Protocol (DHCP) or configured manually. In IPv6, the router advertises the default gateway
address or the host can be configured manually.
In the figure, PC1 and PC2 are configured with the IPv4 address of 192.168.10.1 as the default gateway.
Local Network Route
192.168.10.0/24
Remote Networks
Direct | Pei Bl) = 1 PA
Connection | | R1 |
¥ ,
15
KT)

Having a default gateway configured creates a default route in the routing table of the PC. A default route is the route or pathway your
computer will take when it tries to contact a remote network.


## Bagian 6
<!-- 2026-12-13 18:07:56 -->

=< 8.4.3 A Host Routes to the Default Gateway CA SW |/@
8.4.3 A Host Routes to the Default Gateway
A host routing table will typically include a default gateway. In IPv4, the host receives the IPv4 address of the default gateway either
dynamically from Dynamic Host Configuration Protocol (DHCP) or configured manually. In IPv6, the router advertises the default gateway
address or the host can be configured manually.
In the figure, PC1 and PC2 are configured with the IPv4 address of 192.168.10.1 as the default gateway.
Local Network Route
192.168.10.0/24
Remote Networks
- (TA ——— ~ |
Direct 10 —= 1 Sa
Connection | | R1 |
» :
15
Nee

Having a default gateway configured creates a default route in the routing table of the PC. A default route is the route or pathway your
computer will take when it tries to contact a remote network.
Both PC1 and PC2 will have a default route to send all traffic destined to remote networks to R1.


## Bagian 7
<!-- 2026-12-13 18:08:00 -->

=< 8.4.4 Host Routing Tables CA! Dm @®
8.4.4 Host Routing Tables
On a Windows host, the route print or netstat -r command can be used to display the host routing table. Both commands generate the
same output. The output may seem ovenwhelming at first, but is fairly simple to understand.
The figure displays a sample topology and the output generated by the netstat -r command.
10 —— 1 ow 4
192.168.10.0/24

IPv4 Routing Table for PC1

C:\Users\PC1> netstat -r

(output omitted)

IPv4 Route Table

Active Routes:

Network Destination Netmask Gateway Interface Metric

0.0.0.0 0.0.0.0 192.168.10.1 192.168.10.10 25


## Bagian 8
<!-- 2026-12-13 18:08:03 -->

=< 8.4.4 Host Routing Tables CA! Dm @®
IPv4 Routing Table for PC1
C:\Users\PC1> netstat -r
(output omitted)
IPv4 Route Table
Active Routes:
Network Destination Netmask Gateway Interface Metric
0.0.0.0 0.0.0.0 192.168.10.1 192.168.10.10 25
127.90.0.0 255.0.0.0 On-link 127.0.0.1 306
127.0.0.1 Pi Ep EP On-link 127.0.0.1 306
127.255.255.255 Pi Ep EP On-link 127.0.0.1 306
192.163.10.0 255.255.255.0 On-link 192.168.10.10 281
192.168.10.10 Pi Ep EP On-link 192.168.10.10 281
192.168.108.255 Pi Ep EP On-link 192.168.10.10 281
224.0.8.0 240.0.0.0 On-link 127.0.0.1 306
224.0.8.0 240.0.0.0 On-link 192.168.10.10 281
255.255.255.255 Pi Ep EP On-link 127.0.0.1 306
255.255.255.255 Pi Ep EP On-link 192.168.10.10 281
(output omitted)
Note: The output only displays the IPv4 route table.
Entering the netstat -r command or the equivalent route print command displays three sections related to the current TCP/IP network
connections:
+ Interface List - Lists the Media Access Control (MAC) address and assigned interface number of every network-capable interface
on the host, including Ethernet, Wi-Fi, and Bluetooth adapters.
+ IPv4 Route Table - Lists all known IPv4 routes, including direct connections, local network, and local default routes.


## Bagian 9
<!-- 2026-12-13 18:08:07 -->

=< 8.4.4 Host Routing Tables CA SW |/@
224.0.0.0 240.0.0.0 On-link 127.0.0.1 306
224.0.0.0 240.0.0.0 On-link 192.168.10.10 281
255.255.255.255 Pi Ep EP On-link 127.0.0.1 306
255.255.255.255 Pi Ep EP On-link 192.168.10.10 281
(output omitted)
Note: The output only displays the IPv4 route table.
Entering the netstat -r command or the equivalent route print command displays three sections related to the current TCP/IP network
connections:
+ Interface List - Lists the Media Access Control (MAC) address and assigned interface number of every network-capable interface
on the host, including Ethernet, Wi-Fi, and Bluetooth adapters.
+ IPv4 Route Table - Lists all known IPv4 routes, including direct connections, local network, and local default routes.
+ IPv6 Route Table - Lists all known IPv6 routes, including direct connections, local network, and local default routes.
| | 1) Ing “1 N 6 | ?
\ ‘ae - “ : ~ “ ng. if
|| ¢ | “ » “ ag
4 ‘ Li KN = .
| ( 1 Ii | i
vw - » - = 4
J aa =
4 . 3 yas — = NG =. a)
~ y V ig
. | ‘ ~ A » d ey ~ Vape Tg oi. r .
18 UM - “ as ¢ 4 “4 “
, ‘ + . * -
| (ri ' 4 , Ka “~ 3) -~~p "4 . ’


## Bagian 10
<!-- 2026-12-13 18:08:12 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
| | Tn Pd . j
t - 4
} ‘ it | , ary "8, o wry $ “aan
Question 1
Which statement about host forwarding decisions is true?
O A host cannot ping itself.
O Local hosts can reach each other without the need of a router.
O A remote destination host is on the same local network as the sending host.
O Routing is enabled on switches to discover the best path to a destination.
1 of 3 Questions
Skip All Skip Question Submit


## Bagian 11
<!-- 2026-12-13 18:08:22 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
h 1 a | | 1 4 hd
| ‘ It | . ary "8, o wry $ “aa
' fi | ‘ q . ? 4 7 1 \
< [a] B >
Question 2
Which default gateway statement is true?
O Traffic can only be forwarded outside the local network if there is no default gateway.
O The default gateway address is the IP address of a switch on a remote network.
O The default gateway address is the IP address of the router on the local network.
O A default gateway is required to send packets to other hosts on the local network.
2 of 3 Questions
Skip All Skip Question Submit


## Bagian 12
<!-- 2026-12-13 18:08:28 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA SW |/@
| | 7 ki it~ . F
| ‘ It | , ary "8, 1 2 wre — “aa
| / 4 | a dq . e ' ° | Y
< [ar] @ >
Question 2
Which default gateway statement is true?
O Traffic can only be forwarded outside the local network if there is no default gateway.
| © The default gateway address is the IP address of a switch on a remote network.
O The default gateway address is the IP address of the router on the local network.
O A default gateway is required to send packets to other hosts on the local network.
2 of 3 Questions


## Bagian 13
<!-- 2026-12-13 18:08:32 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
1 | It | , at "8, o wry an
X Jail {az la) >
Question 3
Which two commands could be entered on a Windows host to view its IPv4 and IPv6 routing table? (Choose two.)
O netstat-r
DO netroute -I
0  routeprint
0 print route
0 print net
3 of 3 Questions
Skip All Skip Question Submit


## Bagian 14
<!-- 2026-12-13 18:08:53 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
h 1 . | | | 1 4 »
} ‘ It | , ary "8, 2 wre $ “aa
Vi 1g bd Fi * ; \
Question 1
Which statement about host forwarding decisions is true?
O A remote destination host is on the same local network as the sending host.
©  Ahost cannot ping itself.
O Local hosts can reach each other without the need of a router.
O Routing is enabled on switches to discover the best path to a destination.
1 of 3 Questions
Skip All Skip Question Submit


## Bagian 15
<!-- 2026-12-13 18:09:08 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
h 1 a | | 1 4 hd
| ‘ It | . ary "8, o wry $ “aa
' fi | ‘ q . ? 4 7 1 \
< [a] B >
Question 2
Which default gateway statement is true?
O The default gateway address is the IP address of the router on the local network.
O A default gateway is required to send packets to other hosts on the local network.
O Traffic can only be forwarded outside the local network if there is no default gateway.
O The default gateway address is the IP address of a switch on a remote network.
2 of 3 Questions
Skip All Skip Question Submit


## Bagian 16
<!-- 2026-12-13 18:09:23 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
1 | It | , at "8, o wry an
X Jail {az la) >
Question 3
Which two commands could be entered on a Windows host to view its IPv4 and IPv6 routing table? (Choose two.)
O netstat-r
O  printnet
DO netroute -I
0 print route
0 route print
3 of 3 Questions
Skip All Skip Question Submit


## Bagian 17
<!-- 2026-12-13 18:09:41 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA SW |/@
| OR Ii as a 3
SS
< [ai] fe) (| (AE >
You have scored 67%.
You have not passed the exam.
Select Reset to retake the exam. Remember that you can return to the module for reference or to retake the exam at any time.


## Bagian 18
<!-- 2026-12-13 18:09:45 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN @® 7
TN DRG ee eee 2-5.
€ Jar} {a2} jas | ResuitPage | >
Question 2
Which default gateway statement is true?
The default gateway address is the IP address of the router on the local network.
A default gateway is required to send packets to other hosts on the local network.
Traffic can only be forwarded outside the local network if there is no default gateway.
| x The default gateway address is the IP address of a switch on a remote network. N


## Bagian 19
<!-- 2026-12-13 18:09:54 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
h 1 . | | | 1 4 »
} ‘ It | , ary "8, 2 wre $ “aa
Vi 1g bd Fi * ; \
Question 1
Which statement about host forwarding decisions is true?
O A host cannot ping itself.
O Local hosts can reach each other without the need of a router.
O Routing is enabled on switches to discover the best path to a destination.
O A remote destination host is on the same local network as the sending host.
1 of 3 Questions
Skip All Skip Question Submit


## Bagian 20
<!-- 2026-12-13 18:10:00 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA BN | @
h 1 a | | 1 4 hd
| ‘ It | . ary "8, o wry $ “aa
' fi | ‘ q . ? 4 7 1 \
< [a] B >
Question 2
Which default gateway statement is true?
O The default gateway address is the IP address of a switch on a remote network.
O A default gateway is required to send packets to other hosts on the local network.
O The default gateway address is the IP address of the router on the local network.
O Traffic can only be forwarded outside the local network if there is no default gateway.
2 of 3 Questions
Skip All Skip Question Submit


## Bagian 21
<!-- 2026-12-13 18:10:12 -->

=< 8.4.5 Check Your Understanding - How a Host Routes CA SW |/@
4 ty - °
i) | | : 3 - ad P J 4 —_
< [ai] fe) (| (AE >
You have scored 100%.
Congratulations, you have passed the exam.


## Bagian 22
<!-- 2026-12-13 18:10:17 -->

=< 8.5.1 Router Packet Forwarding Decision CA BN @®
| ) \* - ” “1 ”
lt Pa ary "8, ° wry “3
5 / / La 2 | e 2 t ;
8.5.1 Router Packet Forwarding Decision
The previous topic discussed host routing tables. Most networks also contain routers, which are intermediary devices. Routers also
contain routing tables. This topic covers router operations at the network layer. When a host sends a packet to another host, it consults its
routing table to determine where to send the packet. If the destination host is on a remote network, the packet is forwarded to the default
gateway, which is usually the local router.
What happens when a packet arrives on a router interface?
The router examines the destination IP address of the packet and searches its routing table to determine where to forward the packet.
The routing table contains a list of all known network addresses (prefixes) and where to forward the packet. These entries are known as
route entries or routes. The router will forward the packet using the best (longest) matching route entry.
(Goa )
192.168.10.0/24 2) 209.165.200.224/30 10.1.1.0/24
-10 A .225 .226 A .10
6 GO/0/0 GO/0/1 R2


## Bagian 23
<!-- 2026-12-13 18:10:25 -->

=< 8.5.1 Router Packet Forwarding Decision CA Sn @® Y
The router examines the destination IP address of the packet and searches its routing table to determine where to forward the packet.
The routing table contains a list of all known network addresses (prefixes) and where to forward the packet. These entries are known as
route entries or routes. The router will forward the packet using the best (longest) matching route entry.

we)
192.168.10.0/24 @ 209.165.200.224/30 10.1.1.0/24
Pci Bl) =< 1 Gia 225 226 1 _—== -10 PC2
& G0/0/0 R1 G0/0/1 R2
re
Destination », Address: Destination IPv4 Address:
10.1.1.10 10.1.1.10
1. Packet arrives on the Gigabit Ethernet 0/0/0 interface of router R1. R1 de-encapsulates the Layer 2 Ethemet header and trailer.
2. Router R1 examines the destination IPv4 address of the packet and searches for the best match in its IPv4 routing table. The route entry indicates that this
packet is to be forwarded to router R2.
3. Router R1 encapsulates the packet into a new Ethernet header and trailer, and forwards the packet to the next hop router R2.
The following table shows the pertinent information from the R1 routing table.


## Bagian 24
<!-- 2026-12-13 18:10:30 -->

=< 8.5.1 Router Packet Forwarding Decision CA SW |/@
The following table shows the pertinent information from the R1 routing table.
R1 Routing Table
Rout Next Hop or
jute Exit Interface
192.168.10.0 /24 GO0/0/0
209.165.200.224/30 GO/0/1
10.1.1.0/24 via R2
Default Route 0.0.0.0/0 via R2
; t JIN ng 5. ~~ i , 1 a |
C14 5 ~ ~ » TI £ worms, A J 4g +; .
| | O > ty , 3? NN , | Pe |
> ~ . ' "1N
. 1 2 ‘ 1


## Bagian 25
<!-- 2026-12-13 18:10:34 -->

=< 8.5.2 IP Router Routing Table CA %Nn @®
8.5.2 IP Router Routing Table
The routing table of the router contains network route entries listing all the possible known network destinations.
The routing table stores three types of route entries:

+ Directly-connected networks - These network route entries are active router interfaces. Routers add a directly connected route
when an interface is configured with an IP address and is activated. Each router interface is connected to a different network
segment. In the figure, the directly-connected networks in the R1 IPv4 routing table would be 192.168.10.0/24 and
209.165.200.224/30.

« Remote networks - These network route entries are connected to other routers. Routers learn about remote networks either by
being explicitly configured by an administrator or by exchanging route information using a dynamic routing protocol. In the figure,
the remote network in the R1 IPv4 routing table would be 10.1.1.0/24.

+ Default route - Like a host, most routers also include a default route entry, a gateway of last resort. The default route is used when
there is no better (longer) match in the IP routing table. In the figure, the R1 IPv4 routing table would most likely include a default
route to forward all packets to router R2.

The figure identifies the directly connected and remote networks of router R1.
Internet
Directly connnected Directly connnected
network network Remote Network
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
pci A — AG 225 22 Ge 1 —— 1) pc2
\ 3 GO/0/C Mii GO/0/1  GO/0/ NELLA GO/O/O /


## Bagian 26
<!-- 2026-12-13 18:10:38 -->

=< 8.5.2 IP Router Routing Table CA SW |/@
there is no better (longer) match in the IP routing table. In the figure, the R1 IPv4 routing table would most likely include a default
route to forward all packets to router R2.
The figure identifies the directly connected and remote networks of router R1.
. . Internet
Directly connnected Directly connnected
network network . Remote Network
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
pc1 Al) "— AG 225 my > 1 "— 10
» GO/0/C R1 GO/0/1 GO/0O/ R2 G0/0/0
RI has two directly connected networks:
+ 192.168.10.0/24
+ 209.165.200.224/30
RT also has remote networks (i.e. 10.1.1.0/24 and the internet) that it can learn about.
A router can learn about remote networks in one of two ways:
« Manually - Remote networks are manually entered into the route table using static routes.
+ Dynamically - Remote routes are automatically learned using a dynamic routing protocol.


## Bagian 27
<!-- 2026-12-13 18:10:41 -->

=< 8.5.3 Static Routing CA SW |/@
8.5.3 Static Routing
Static routes are route entries that are manually configured. The figure shows an example of a static route that was manually configured
on router R1. The static route includes the remote network address and the IP address of the next hop router.
Internet
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
10 — 1 Oa 225 226 a 1 — 10 Py
3 Go/0/c BEI GO/0/1 R2 ea
R1 (config)# ip route 10.1.1.0 255.255.255.0 209.165.200.226
Remote network address IP adress of next hop router
RI is manually configured with a static route to reach the 10.1.1.0/24 network. If this path changes, R1 will require a new static route.
If there is a change in the network topology, the static route is not automatically updated and must be manually reconfigured. For
example, in the figure R1 has a static route to reach the 10.1.1.0/24 network via R2. If that path is no longer available, R1 would need to
be reconfigured with a new static route to the 10.1.1.0/24 network via R3. Router R3 would therefore need to have a route entry in its
routing table to send packets destined for 10.1.1.0/24 to R2.


## Bagian 28
<!-- 2026-12-13 18:10:46 -->

=< 8.5.3 Static Routing CA Hm @®
R1 (config)# ip route 10.1.1.0 255.255.255.0 209.165.200.226
Remote network address IP adress of next hop router
RI is manually configured with a static route to reach the 10.1.1.0/24 network. If this path changes, R1 will require a new static route.
If there is a change in the network topology, the static route is not automatically updated and must be manually reconfigured. For
example, in the figure R1 has a static route to reach the 10.1.1.0/24 network via R2. If that path is no longer available, R1 would need to
be reconfigured with a new static route to the 10.1.1.0/24 network via R3. Router R3 would therefore need to have a route entry in its
routing table to send packets destined for 10.1.1.0/24 to R2.
10.1.1.0/24
— ay pc2
Ka
S
R2
192.168.10.0/24
pei Hk) == iow
GO0/0/C Wy
»
bd
ar
R3


## Bagian 29
<!-- 2026-12-13 18:10:49 -->

=< 8.5.3 Static Routing CA SW |/@
10.1.1.0/24
— aly pc2
Ka
S
> “~~
R2
192.168.10.0/24
pci Bi —ag 1 Ga
GO0/0/C Wy
”
™“~
Pa
R3
If the route from RT via R2 is no longer available, 3 new static route via R3 would need to be configured. A static route does not automatically adjust for topology
changes.
Static routing has the following characteristics:

+ A static route must be configured manually.
+ The administrator needs to reconfigure a static route if there is a change in the topology and the static route is no longer viable.
+ A static route is appropriate for a small network and when there are few or no redundant links.


## Bagian 30
<!-- 2026-12-13 18:10:53 -->

=< 8.5.4 Dynamic Routing CA SW |/@
8.5.4 Dynamic Routing
A dynamic routing protocol allows the routers to automatically learn about remote networks, including a default route, from other routers.
Routers that use dynamic routing protocols automatically share routing information with other routers and compensate for any topology
changes without involving the network administrator. If there is a change in the network topology, routers share this information using the
dynamic routing protocol and automatically update their routing tables.
Dynamic routing protocols include OSPF and Enhanced Interior Gateway Routing Protocol (EIGRP). The figure shows an example of
routers R1 and R2 automatically sharing network information using the routing protocol OSPF.
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
pci BU) — 1 Oa 25 226 Ma 1 0 10 gg
oe G0/0/0 R1 G0/0/1 R2

+ RI is using the routing protocol OSPF to let R2 know about the 192. 168.10.0/24 network.

« R2 is using the routing protocol OSPF to let R1 know about the 10.1.1.0/24 network.
Rasic confinuratinn only requires the network administrator tn enahle the directly cannected networks within the dvnamic routing


## Bagian 31
<!-- 2026-12-13 18:10:57 -->

=< 8.5.4 Dynamic Routing CA SW |/@
192.168.10.0/24 209.165.200.224/30 10.1.1.024
Por BW y 1 Gia 225 226 Ma 1 "— 10 cz
P G0/0/0 NG GO/O/1 R2
+ RI is using the routing protocol OSPF to let R2 know about the 192. 168.10.0/24 network.
« R2 is using the routing protocol OSPF to let R1 know about the 10.1.1.0/24 network.
Basic configuration only requires the network administrator to enable the directly connected networks within the dynamic routing
protocol. The dynamic routing protocol will automatically do as follows:
+ Discover remote networks
+ Maintain up-to-date routing information
+ Choose the best path to destination networks
+ Attempt to find a new best path if the current path is no longer available
When a router is manually configured with a static route or learns about a remote network dynamically using a dynamic routing protocol,
the remote network address and next hop address are entered into the IP routing table. As shown in the figure, if there is a change in the
network topology, the routers will automatically adjust and attempt to find a new best path.
10.1.1.0/24


## Bagian 32
<!-- 2026-12-13 18:11:00 -->

=< 8.5.4 Dynamic Routing CA SW |/@
Protocol. ine aynamic rouung protocol will automatically ao as TOIIOWS:
+ Discover remote networks
+ Maintain up-to-date routing information
+ Choose the best path to destination networks
+ Attempt to find a new best path if the current path is no longer available
When a router is manually configured with a static route or learns about a remote network dynamically using a dynamic routing protocol,
the remote network address and next hop address are entered into the IP routing table. As shown in the figure, if there is a change in the
network topology, the routers will automatically adjust and attempt to find a new best path.
10.1.1.0/24
— aly pc2
= ay iw
P Pa
R2
192.168.10.0/24
pci Bl — iw
GO/0/C TE
TA
Path
R3
New best path
RI, R2, and R3 are using the dynamic routing protocol OSPF. If there is a network topology change, they can automatically adjust to find a new best path.


## Bagian 33
<!-- 2026-12-13 18:11:04 -->

=< 8.5.4 Dynamic Routing CA BWG
RI, R2, and R3 are using the dynamic routing protocol OSPF. If there is a network topology change, they can automatically adjust to find a new best path.
Note: It is common for some routers to use a combination of both static routes and a dynamic routing protocol.
«6 1 de . re. . OF
The Pj | 1 , « a . ' MN
, ‘ e Li 7 1 N
| 11 “ . * <= ty
TA. an 7 | - © t Yg 4
a“ ‘ 7 aa bs y ~ J .
1 wo ee ee eae Tae has * " | f _ i
2 ‘+ “ . + . . is .
= | 1, ; 9 =. 4. 4 @ | &¢ 1 J yA 1
an, . IN, - NA. ,
A eo : aS
| / z
IX e c
| "P3 p "
2 rs ~ a
8.5.5 Video- IPv4 Router Routing Tables
Unlika a hact camnuiter routing tabla thara ara nn cohimn haadinnac Idantifiinn the infarmatinn cantainad in the routing tahla of a router It


## Bagian 34
<!-- 2026-12-13 18:11:07 -->

=< 8.5.5 Video- IPv4 Router Routing Tables CA SW |/@
8.5.5 Video- IPv4 Router Routing Tables
Unlike a host computer routing table, there are no column headings identifying the information contained in the routing table of a router. It
is important to learn the meaning of the different items included in each entry of the routing table.
Click Play in the figure to view an introduction to the IPv4 routing table.
Video — IPv4 Router Routing Table
This video will explain the information in the IPv4 router routing table.


## Bagian 35
<!-- 2026-12-13 18:11:42 -->

=< 8.5.6 Introduction to an IPv4 Routing Table CA BN | @
8.5.6 Introduction to an IPv4 Routing Table
Notice in the figure that R2 is connected to the internet. Therefore, the administrator configured R1 with a default static route sending
packets to R2 when there is no specific entry in the routing table that matches the destination IP address. R1 and R2 are also using OSPF
routing to advertise directly connected networks.
C mere)
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
10 A .225 .226 1 10
GO/0/C GO/0/1 R2
yg /0/ /O/
R1# show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
Ni - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, su - IS-IS summary, L1 - IS-IS level-1, L2 - IS-IS level-2
ia - IS-IS inter area, * - candidate default, U - per-user static route
o - ODR, P - periodic downloaded static route, H - NHRP, 1 - LISP
a - application route
+ - replicated route, % - next hop override, p - overrides from PfR
Gateway of last resort is 209.165.200.226 to network 0.0.0.0
St @.0.0.0/@ [1/0] via 209.165.200.226, GigabitEthernetO/@/1
10.0.0.0/24 is subnetted, 1 subnets
oO 10.1.1.@ [110/2] via 209.165.200.226, 00:02:45, GigabitEthernet0/0/1


## Bagian 36
<!-- 2026-12-13 18:11:47 -->

=< 8.5.6 Introduction to an IPv4 Routing Table CA BN | @
C mame)
192.168.10.0/24 209.165.200.224/30 10.1.1.0/24
-10 1 .225 .226 A 10
GO/0/C GO/0/1 R2
»
R1# show ip route
Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
Ni - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, su - IS-IS summary, L1 - IS-IS level-1, L2 - IS-IS level-2
ia - IS-IS inter area, * - candidate default, U - per-user static route
o - ODR, P - periodic downloaded static route, H - NHRP, 1 - LISP
a - application route
+ - replicated route, % - next hop override, p - overrides from PfR
Gateway of last resort is 209.165.200.226 to network 0.0.0.0
St @.0.0.0/@ [1/0] via 209.165.200.226, GigabitEthernetO/@/1
10.0.0.0/24 is subnetted, 1 subnets
Oo 10.1.1.@ [110/2] via 209.165.200.226, 00:02:45, GigabitEthernet@/0/1
192.168.10.0/24 is variably subnetted, 2 subnets, 2 masks
c 192.168.10.0/24 is directly connected, GigabitEthernete/0/0
L 192.168.1@.1/32 is directly connected, GigabitEthernete/0/0
209.165.200.0/24 is variably subnetted, 2 subnets, 2 masks
c 209.165.200.224/30 is directly connected, GigabitEthernet@/0/1
L 209 .165.200.225/32 is directly connected, GigabitEthernet@/0/1
R1#
The show ip route privileged EXEC mode command is used to view the IPv4 routing table on a Cisco IOS router. The example shows the


## Bagian 37
<!-- 2026-12-13 18:11:51 -->

=< 8.5.6 Introduction to an IPv4 Routing Table CA BN | @
c 192.168.10.0/24 is directly connected, GigabitEthernete/0/0
L 192.168.1@.1/32 is directly connected, GigabitEthernete/0/0
209.165.200.0/24 is variably subnetted, 2 subnets, 2 masks
c 209.165.200.224/30 is directly connected, GigabitEthernet@/0/1
L 209 .165.200.225/32 is directly connected, GigabitEthernet@/0/1
R1#
The show ip route privileged EXEC mode command is used to view the IPv4 routing table on a Cisco IOS router. The example shows the
IPv4 routing table of router R1. At the beginning of each routing table entry is a code that is used to identify the type of route or how the
route was learned. Common route sources (codes) include these:
+ L - Directly connected local interface IP address
+ C - Directly connected network
“ S - Static route was manually configured by an administrator
+ O- OSPF
+ D- EIGRP
The routing table displays all of the known IPv4 destination routes for R1.
A directly connected route is automatically created when a router interface is configured with IP address information and is activated. The
router adds two route entries with the codes C (i.e., the connected network) and L (i.e., the local interface IP address of the connected
network). The route entries also identify the exit interface to use to reach the network. The two directly connected networks in this
example are 192.168.10.0/24 and 209.165.200.224/30.
Routers R1 and R2 are also using the OSPF dynamic routing protocol to exchange router information. In the example routing table, R1 has
a route entry for the 10.1.1.0/24 network that it learned dynamically from router R2 via the OSPF routing protocol.
A default route has a network address of all zeroes. For example, the IPv4 network address is 0.0.0.0. A static route entry in the routing
table begins with a code of S*, as highlighted in the example.


## Bagian 38
<!-- 2026-12-13 18:12:04 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA BN @®
¢ 4
| | uu 4 4 AN “
| lt | , ary "8, 2 ws (AA
« @ >
Question 1
What is the command used on a Cisco IOS router to view the routing table?
©O  showrouting table
© _ netstart -r
O  showip route
© route print
1 of 5 Questions
Skip All Skip Question Submit


## Bagian 39
<!-- 2026-12-13 18:12:14 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA BN @®
h 1 . | ; | 1 4 »
} ‘ it | . ary "8, o wry $ “aa
Vi 1g bd Fi * ; \
< [a] @ >
Question 2
What does a code of “O” indicate next to a route in the routing table?
O A directly connected route
O A gateway of last resort
O A route with an administrative distance of 0
O A route learned dynamically from OSPF
2 of 5 Questions
Skip All Skip Question Submit


## Bagian 40
<!-- 2026-12-13 18:12:28 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA BN @®
| ‘ It | : a H | "8, » “Sa! i
i fi ‘ee e 20,1 |
AN @ >
Question 3
This type of route is also known as a gateway of last resort.
© Default route
O Directly connected route
© Static route
©O Remote route
3 of 5 Questions
Skip All Skip Question Submit


## Bagian 41
<!-- 2026-12-13 18:12:45 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA SW |/@
| | -~ 3 : F
| ‘ It | , ary "8, 2 wr! — “aa
| / 4 | a d . ? ' ° | 1
SN | »
Question 3
This type of route is also known as a gateway of last resort.
| @ Default route |
O Directly connected route
© Static route
©O Remote route
3 of 5 Questions


## Bagian 42
<!-- 2026-12-13 18:12:47 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA BN @®
h 1 a ; | 1 4 bd
| ‘ it | . ary "8, o wry $ “aa
' fi | ‘ q . ? 4 7 1 \
€ far] {a2} jas laa >
Question 4
Which is a characteristic of static routes?
O They are advertised to directly connected neighbors.
O They are manually configured.
O They automatically adjust to a change in network topology.
O They are appropriate when there are many redundant links.
4 of 5 Questions
Skip All Skip Question Submit


## Bagian 43
<!-- 2026-12-13 18:13:37 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA BN @®
4 | ; | 1 4 "
} ‘ It | , ary "8, 2 wry $ “aa
Vi 1g bd Fi * ; \
X far} {a2} Jas} Jaa las >
Question 5
True or False? A router can be configured with a combination of both static routes and a dynamic routing protocol.
0D True
© Fase
5 of 5 Questions
Skip All Skip Question Submit


## Bagian 44
<!-- 2026-12-13 18:13:44 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA SW |/@
i) | ~ : a » - 3
N | . . - @ J 4 —
< (an) fe) (as) (aa) [cs] MERE >
You have scored 80%.
Congratulations, you have passed the exam.


## Bagian 45
<!-- 2026-12-13 18:13:47 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing (3 Q & EN @ al
"5
€ [ar] {a2} {a3} (aa) (as) MEME >
Question 5
True or False? A router can be configured with a combination of both static routes and a dynamic routing protocol.
True


## Bagian 46
<!-- 2026-12-13 18:13:50 -->

=< 8.5.7 Check Your Understanding - Introduction to Routing CA SW |/@
€ [ar] {a2} {a3} (aa) (as) MERE >
Question 4
Which is a characteristic of static routes?
They are advertised to directly connected neighbors.
| Y They are manually configured. N
They automatically adjust to a change in network topology.
They are appropriate when there are many redundant links.


## Bagian 47
<!-- 2026-12-13 18:13:59 -->

=< 8.6.1 What did | learn in this module? CA BN @®
8.6.1 What did I learn in this module?
Network Layer Characteristics
The network layer (OSI Layer 3) provides services to allow end devices to exchange data across networks. IPv4 and IPv6 are the principle
network layer communication protocols. The network layer also includes the routing protocol OSPF and messaging protocols such as
ICMP. Network layer protocols perform four basic operations: addressing end devices, encapsulation, routing, and de-encapsulation. IPv4
and IPv6 specify the packet structure and processing used to carry the data from one host to another host. IP encapsulates the transport
layer segment by adding an IP header, which is used to deliver the packet to the destination host. The IP header is examined by Layer 3
devices (i.e., routers) as it travels across a network to its destination. The characteristics of IP are that it is connectionless, best effort,
and media independent. IP is connectionless, meaning that no dedicated end-to-end connection is created by IP before data is sent. The
IP protocol does not guarantee that all packets that are delivered are, in fact, received. This is the definition of the unreliable, or best
effort characteristic. IP operates independently of the media that carry the data at lower layers of the protocol stack.
IPv4 Packet
An IPv4 packet header consists of fields containing information about the packet. These fields contain binary numbers which are
examined by the Layer 3 process. The binary values of each field identify various settings of the IP packet. Significant fields in the IPv4
packet header include: version, DS, header checksum, TTL, protocol, and the source and destination IPv4 addresses.
IPv6 Packet
IPv6 is designed to overcome the limitations of IPv4 including: IPv4 address depletion, lack of end-to-end connectivity, and increased
network complexity. IPv6 increases the available address space, improves packet handling, and eliminates the need for NAT. The fields in
the IPv6 packet header include: version, traffic class, flow label, payload length, next header, hop limit, and the source and destination
IPv6 addresses.
How a Host Routes
A host can send a packet to itself, another local host, and a remote host. In IPv4, the source device uses its own subnet mask along with


## Bagian 48
<!-- 2026-12-13 18:14:04 -->

=< 8.6.1 What did | learn in this module? CA SW |/@
IPv4 Packet
An IPv4 packet header consists of fields containing information about the packet. These fields contain binary numbers which are
examined by the Layer 3 process. The binary values of each field identify various settings of the IP packet. Significant fields in the IPv4
packet header include: version, DS, header checksum, TTL, protocol, and the source and destination IPv4 addresses.
IPv6 Packet
IPv6 is designed to overcome the limitations of IPv4 including: IPv4 address depletion, lack of end-to-end connectivity, and increased
network complexity. IPv6 increases the available address space, improves packet handling, and eliminates the need for NAT. The fields in
the IPv6 packet header include: version, traffic class, flow label, payload length, next header, hop limit, and the source and destination
IPv6 addresses.
How a Host Routes
A host can send a packet to itself, another local host, and a remote host. In IPv4, the source device uses its own subnet mask along with
its own IPv4 address and the destination IPv4 address to determine whether the destination host is on the same network. In IPv6, the
local router advertises the local network address (prefix) to all devices on the network, to make this determination. The default gateway is
the network device (i.e., router) that can route traffic to other networks. On a network, a default gateway is usually a router that has a
local IP address in the same address range as other hosts on the local network, can accept data into the local network and forward data
out of the local network, and route traffic to other networks. A host routing table will typically include a default gateway. In IPv4, the host
receives the IPv4 address of the default gateway either dynamically via DHCP or it is configured manually. In IPv6, the router advertises
the default gateway address, or the host can be configured manually. On a Windows host, the route print or netstat -r command can be
used to display the host routing table.
Introduction to Routing
When a host sends a packet to another host, it consults its routing table to determine where to send the packet. If the destination host is
on a remote network, the packet is forwarded to the default gateway which is usually the local router. What happens when a packet
arrives on a router interface? The router examines the packet's destination IP address and searches its routing table to determine where
to forward the packet. The routing table contains a list of all known network addresses (prefixes) and where to forward the packet. These
entries are known as route entries or routes. The router will forward the packet using the best (longest) matching route entry. The routing
table of a router stores three types of route entries: directly connected networks, remote networks, and a default route. Routers learn
about remote networks manually, or dynamically using a dynamic routing protocol. Static routes are route entries that are manually
configured. Static routes include the remote network address and the IP address of the next hop router. OSPF and EIGRP are two
dynamic routing protocols. The show ip route privileged EXEC mode command is used to view the IPv4 routing table on a Cisco IOS
router. At the beginning of an IPv4 routing table is a code that is used to identify the type of route or how the route was learned. Common
route sources (codes) include:


## Bagian 49
<!-- 2026-12-13 18:14:07 -->

=< 8.6.1 What did | learn in this module? CA SW |/@
ule UEIdUIL Yaleway dUuUrESS, Or UIE NOSL Call DE COMNQUIEU Inanuany. UN a WINGOWS IOSI, UE FOULE print Or NELLA 7 CONIITIarla Call ve
used to display the host routing table.
Introduction to Routing
When a host sends a packet to another host, it consults its routing table to determine where to send the packet. If the destination host is
on a remote network, the packet is forwarded to the default gateway which is usually the local router. What happens when a packet
arrives on a router interface? The router examines the packet's destination IP address and searches its routing table to determine where
to forward the packet. The routing table contains a list of all known network addresses (prefixes) and where to forward the packet. These
entries are known as route entries or routes. The router will forward the packet using the best (longest) matching route entry. The routing
table of a router stores three types of route entries: directly connected networks, remote networks, and a default route. Routers learn
about remote networks manually, or dynamically using a dynamic routing protocol. Static routes are route entries that are manually
configured. Static routes include the remote network address and the IP address of the next hop router. OSPF and EIGRP are two
dynamic routing protocols. The show ip route privileged EXEC mode command is used to view the IPv4 routing table on a Cisco IOS
router. At the beginning of an IPv4 routing table is a code that is used to identify the type of route or how the route was learned. Common
route sources (codes) include:
L - Directly connected local interface IP address
C - Directly connected network
S - Static route was manually configured by an administrator
O - Open Shortest Path First (OSPF)
D - Enhanced Interior Gateway Routing Protocol (EIGRP)
- ~ lt A
Ka “ :
7 "
G L 1
4. = . P


## Bagian 50
<!-- 2026-12-13 18:14:11 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
Module Ouiz - Network Layer
@ Instructions:
+ The exam consists of 13 questions and 70% is required to pass.
» You have unlimited attempts to pass the exam.
» You have no time limit per attempt to pass the exam.


## Bagian 51
<!-- 2026-12-13 18:14:15 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www

Ouestion 1
Which command can be used on a Windows host to display the routing table?

© _ netstat -s

© _ netstat -r

© tracert

O show ip route

1 of 13 Questions
Skip All Skip Question Submit


## Bagian 52
<!-- 2026-12-13 18:14:23 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
< [a] B >
Question 2
What information is added during encapsulation at OSI Layer 3?
O Source and destination MAC
O Source and destination port number
O Source and destination IP address
O Source and destination application protocol
2 of 13 Questions
Skip All Skip Question Submit


## Bagian 53
<!-- 2026-12-13 18:19:12 -->

=< 8.6.2 Module Quiz - Network Layer CA BN @® 7
_. S1 II TH MES Tee. ee waw CO eee
< |ar) >

Question 2
What information is added during encapsulation at OSI Layer 3?

O Source and destination MAC

O Source and destination port number
| O Source and destination IP address |

O Source and destination application protocol

2 of 13 Questions
Skip All Skip Question Submit


## Bagian 54
<!-- 2026-12-13 18:19:16 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
NN @ >
Question 3
How does the network layer use the MTU value?
O The network layer depends on the data link layer to set the MTU, and adjusts the speed of transmission to
accommodate it.
O To increase speed of delivery, the network layer ignores the MTU.
O The network layer depends on the higher level layers to determine the MTU.
O The MTU is passed to the network layer by the data link layer.
3 of 13 Questions
Skip All Skip Question Submit


## Bagian 55
<!-- 2026-12-13 18:19:29 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar] faz} Jaa) {aa} (3 >
Question 4
Which characteristic describes an IPv6 enhancement over IPv4?
O Both IPv4 and IPv6 support authentication, but only IPv6 supports privacy capabilities.
© IPv6 addresses are based on 128-bit flat addressing as opposed to IPv4 which is based on 32-bit hierarchical |
addressing.
O The IPv6 header is simpler than the IPv4 header is, which improves packet handling.
O The IPv6 address space is four times bigger than the IPv4 address space.
4 of 13 Questions


## Bagian 56
<!-- 2026-12-13 18:19:33 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar} {a2} Jas} Jaa (3 >
Question 5
Which statement accurately describes a characteristic of IPv4?
O IPv4 natively supports IPsec.
O IPv4 has a 32-bit address space.
O All IPv4 addresses are assignable to hosts.
O An IPv4 header has fewer fields than an IPv6 header has.
5 of 13 Questions
Skip All Skip Question Submit


## Bagian 57
<!-- 2026-12-13 18:19:42 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar) {a2| {a3} (aa) (es) (B >
Question 6
When a router receives a packet, what information must be examined in order for the packet to be forwarded to a remote destination?
© __ Destination MAC address
© Destination IP address
© _ Source MAC address
© _ Source IP address
6 of 13 Questions
Skip All Skip Question Submit


## Bagian 58
<!-- 2026-12-13 18:20:46 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ {ar {a2| {as} (aa) (as) (ae) [i >
Question 7
A computer has to send a packet to a destination host in the same LAN. How will the packet be sent?
O The packet will be sent to the default gateway first, and then, depending on the response from the gateway, it may be
sent to the destination host.
O The packet will be sent directly to the destination host.
O The packet will first be sent to the default gateway, and then from the default gateway it will be sent directly to the
destination host.
O The packet will be sent only to the default gateway.
7 of 13 Questions
Skip All Skip Question Submit


## Bagian 59
<!-- 2026-12-13 18:20:52 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar) {a2| {a3} (aa) (as) (ae) fa) KI >
Question 8
Which IPv4 address can a host use to ping the loopback interface?
O 126001
O 126000
O _ 127.0.0.0
O 127.001
8 of 13 Questions
Skip All Skip Question Submit


## Bagian 60
<!-- 2026-12-13 18:21:00 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Ja) (az) (as) (aa) (as) [a6] far) (ae) (Bl >
Question 9
When a connectionless protocol is in use at a lower layer of the OSI model, how is missing data detected and retransmitted if necessary?
O Network layer IP protocols manage the communication sessions if connection-oriented transport services are not
available.
O Connectionless acknowledgements are used to request retransmission.
O The best-effort delivery process guarantees that all packets that are sent are received.
O Upper-layer connection-oriented protocols keep track of the data received and can request retransmission from the
upper-level protocols on the sending host.
9 of 13 Questions
Skip All Skip Question Submit


## Bagian 61
<!-- 2026-12-13 18:21:08 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar) {a2| {a3} (aa) [as] (as) [a7] (as) (ae) BB >
Question 10
What was the reason for the creation and implementation of IPv6?
O To relieve IPv4 address depletion
O To allow NAT support for private addressing
O To make reading a 32-bit address easier
O To provide more address space in the Internet Names Registry
10 of 13 Questions
Skip All Skip Question Submit


## Bagian 62
<!-- 2026-12-13 18:21:13 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ larl laz| jas} Jaal |as| jas} jaz] jas} (ae ad Bi >
Question 11
Which information is used by routers to forward a data packet toward its destination?
© __ Destination IP address
O Destination data-link address
© _ Source IP address
O Source data-link address
11 of 13 Questions
Skip All Skip Question Submit


## Bagian 63
<!-- 2026-12-13 18:21:23 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ Jar} {a2} fas} aa} fas} Jas! faz} jas} jag} laid jan rz >
Question 12
Which field in an IPv4 packet header will typically stay the same during its transmission?
O Flag
© _ Destination Address
©  Time-to-Live
O Packet Length
12 of 13 Questions
Skip All Skip Question Submit


## Bagian 64
<!-- 2026-12-13 18:21:36 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@
.. BL II TH MET santi, aw waw www
€ larl a2} jas} jaa} |as| jas) jaz} jas} jae} laid (aril jar arg >
Question 13
Which field in an IPv6 packet is used by the router to determine if a packet has expired and should be dropped?
© _ No Route to Destination
O TL
© _ Address Unreachable
O Hop Limit
13 of 13 Questions
Skip All Skip Question Submit


## Bagian 65
<!-- 2026-12-13 18:21:45 -->

=< 8.6.2 Module Quiz - Network Layer CA SW |/@

.. BL II TH MET santi, aw waw www
« {a1} (ae) [a3] (aa (os) (as) (ar) (as) [22] (eno) fan) (ang fas) MEREKA >

( 31%

You have scored 31%.
You have not passed the exam.
Select Reset to retake the exam. Remember that you can return to the module for reference or to retake the exam at any time.
Review Assessment

