## Bagian 1

<!-- 2026-11-25 19:39:52 -->

3.0.1 Why should I take this module?
Welcome to Protocols and Models!
You know the basic components of a simple network, as well as initial configuration. But after you have configured and connected these
components, how do you know they will work together? Protocols! Protocols are sets of agreed upon rules that have been created by
standards organizations. But, because you cannot pick up a rule and look closely at it, how do you truly understand why there is such a
rule and what it is supposed to do? Models! Models give you a way to visualize the rules and their place in your network. This module
gives you an overview of network protocols and models. You are about to have a much deeper understanding of how networks actually
work!

- =~ ih ~~ = cr -

| (4 . ‘ ‘ . au) ' , » ~~

| > » Mi f "

## Bagian 2

<!-- 2026-11-25 19:40:01 -->

3.0.2 What will I learn to do in this module?
Module Title: Protocols and Models
Module Objective: Explain how network protocols enable devices to access local and remote network resources.
Topic Title Topic Objective
The Rules Describe the types of rules that are necessary to successfully communicate.
Protocols Explain why protocols are necessary in network communication.
Protocol Suites Explain the purpose of adhering to a protocol suite.
nanda Explain the role of standards organizations in establishing protocols for network interoperability.
Organizations
Explain how the TCP/IP model and the OSI model are used to facilitate standardization in the
Reference Models are
communication process.
Data Encapsulation Explain how data encapsulation allows data to be transported across the network.

## Bagian 3

<!-- 2026-11-25 19:40:05 -->

Organizations td tt SALA AA oa oi AG ke “AL AMA Lo | 1 SALAK AL LM MA MAA Al AK gg
Explain how the TCP/IP model and the OSI model are used to facilitate standardization in the
Reference Models 0.
communication process.
Data Encapsulation Explain how data encapsulation allows data to be transported across the network.
Data Access Explain how local hosts access local resources on a network.
= | A , ~_~ i ; , “ey | ti | y j - 7 i
a “ P3 1. 3 4
| \> | aft
VA | ef . 5 m # 4
MM ' | LN Nad 4 4
* ° “ > ” 7 -*™ :
| | . | 1 k 1 .
, Ip | Goa Ga =
. 1 75 . _ . . “ NG "3
| j | io nyi a. \* = . d > ~ ie 1

## Bagian 4

<!-- 2026-11-25 19:40:08 -->

3.0.3 Class Activity - Design a Communications System
You have just purchased a new automobile for your personal use. After driving the car for a week or so, you find that it is not working
correctly. Discussing the problem with several of your peers, you decide to take it to an automotive repair facility that they highly
recommend. It is the only repair facility located in close proximity.
When you arrive at the repair facility, you find that all the mechanics speak another language. You are having difficulty explaining the
automobile’s performance problems, but the repairs really need to be done. You are not sure you can drive it back home to research
other options.
You must find a way to work with the repair facility to ensure your automobile is fixed correctly.
How will you communicate with the mechanics? Design a communications model to ensure that the car is properly repaired.

B Design a Communications System

## Bagian 5

<!-- 2026-11-25 19:40:14 -->

3.1.1 Video - Devices in a Bubble
Click Play in the figure to view a video explaining how a network device operates within a network.
Video — Devices in a Bubble
This video will explain the protocols devices use to see their place in the
network and communicate with other devices.

## Bagian 6

<!-- 2026-11-25 19:40:19 -->

3.1.2 Communications Fundamentals
Networks vary in size, shape, and function. They can be as complex as devices connected across the internet, or as simple as two
computers directly connected to one another with a single cable, and anything in-between. However, simply having a wired or wireless
physical connection between end devices is not enough to enable communication. For communication to occur, devices must know
“how” to communicate.
People exchange ideas using many different communication methods. However, all communication methods have the following three
elements in common:
. Message source (sender) - Message sources are people, or electronic devices, that need to send a message to other individuals
or devices.
. Message Destination (receiver) - The destination receives the message and interprets it.

- Channel - This consists of the media that provides the pathway over which the message travels from source to destination.
  e , ’ © “ |
  3 » »
  PN . Y

## Bagian 7

<!-- 2026-11-25 19:40:38 -->

3.1.3 Communication Protocols
Sending a message, whether by face-to-face communication or over a network, is governed by rules called protocols. These protocols
are specific to the type of communication method being used. In our day-to-day personal communication, the rules we use to
communicate over one medium, like a telephone call, are not necessarily the same as the rules for using another medium, such as
sending a letter.
The process of sending a letter is similar to communication that occurs in computer networks.

Click each button for an analogy and a network example of the communication process.

Analogy Network

Analogy

Click Play in the figure to view an animation of two people communicating face-to-face.

Prior to communicating, they must agree on how to communicate. If the communication is using voice, they must first agree on the

language. Next, when they have a message to share, they must be able to format that message in a way that is understandable.

If someone uses the English language. but poor sentence structure, the message can easily be misunderstood. Each of these tasks

## Bagian 8

<!-- 2026-11-25 19:40:46 -->

Click each button for an analogy and a network example of the communication process.
Kwon

Analogy
Click Play in the figure to view an animation of two people communicating face-to-face.
Prior to communicating, they must agree on how to communicate. If the communication is using voice, they must first agree on the
language. Next, when they have a message to share, they must be able to format that message in a way that is understandable.
If someone uses the English language, but poor sentence structure, the message can easily be misunderstood. Each of these tasks
describe protocols that are used to accomplish communication.

Message Signal Signal Message

Message >| Transmitter | P Transmission » Receiver » Message

source Medium Destination

## Bagian 9

<!-- 2026-11-25 19:40:50 -->

—-ac''€iii 5 |
Analogy ow
Network
Click Play in the figure to view an animation of two devices communicating.

Prior to communicating, the devices must agree on how to communicate. They must also format the message in a way that is
understandable.
As shown in the animation, this is also true for computer communication.
Message Signal Signal Message
na

## Bagian 10

<!-- 2026-11-25 19:41:05 -->

3.1.4 Rule Establishment
Before communicating with one another, individuals must use established rules or agreements to govern the conversation. Consider this
message for example:

humans communication between govern rules. It is verydifficult tounderstand messages that are not correctly formatt
Notice how it is difficult to read the message because it is not formatted properly. It should be written using rules (i.e., protocols) that are
necessary for effective communication. The example shows the message which is now properly formatted for language and grammar.

Rules govern communication between humans. It is very difficult to understand messages that are not correctly forma
Protocols must account for the following requirements to successfully deliver a message that is understood by the receiver:

- An identified sender and receiver

« Common language and grammar

- Speed and timing of delivery

« Confirmation or acknowledament reauirements

## Bagian 11

<!-- 2026-11-25 19:41:10 -->

RE a TE HE OS -—2 eae eee ee — PPPA ‘ri = OO —\_———————
3.1.4 Rule Establishment
Before communicating with one another, individuals must use established rules or agreements to govern the conversation. Consider this
message for example:
humans communication between govern rules. It is verydifficult tounderstand messages that are not correctly format
Notice how it is difficult to read the message because it is not formatted properly. It should be written using rules (i.e., protocols) that are
necessary for effective communication. The example shows the message which is now properly formatted for language and grammar.
Rules govern communication between humans. It is very difficult to understand messages that are not correctly forma
Pratarals must account for the following reauirements ta successfully deliver a messane that is understnnd hv the receiver’

## Bagian 12

<!-- 2026-11-25 19:41:12 -->

Notice how it is difficult to read the message because it is not formatted properly. It should be written using rules (i.e., protocols) that are
necessary for effective communication. The example shows the message which is now properly formatted for language and grammar.
Rules govern communication between humans. It is very difficult to understand messages that are not correctly forma
Protocols must account for the following requirements to successfully deliver a message that is understood by the receiver:

- An identified sender and receiver
- Common language and grammar
  . Speed and timing of delivery

* Confirmation or acknowledgment requirements
  n f | |
  | | i : Tara NG em .
* a. - - Ta ~ - en P nd 22
  au t 1 AO P MAN - Is .
  . : , " ’
  FO Ta . ” =} f ~
  d 7 .

## Bagian 13

<!-- 2026-11-25 19:41:16 -->

3.1.5 Network Protocol Reguirements
The protocols that are used in network communications share many of these fundamental traits. In addition to identifying the source and
destination, computer and network protocols define the details of how a message is transmitted across a network. Common computer
protocols include the following reguirements:
. Message encoding

- Message formatting and encapsulation
  . Message size
- Message timing
- Message delivery options
  6 1+. 7 S =
  J ; i Ve ee ma ™~ ™~ - —
  / ... —— > “>a _ :
  1 | , ». . “ a © ~~, 4 3 - _ a | F Tg
  Pad : » > - SS ah
  > “ we “ 1
  > (re | , ’ © a 2, —- "4 ~
  > ~ i 2"

## Bagian 14

<!-- 2026-11-25 19:41:25 -->

3.1.6 Message Encoding
One of the first steps to sending a message is encoding. Encoding is the process of converting information into another acceptable form,
for transmission. Decoding reverses this process to interpret the information.
Click each button for an analogy and a network example of message encoding.
Analogy Network
Analogy
Imagine a person calls a friend to discuss the details of a beautiful sunset. Click Play in the figure to view an animation of message
encoding.
To communicate the message, she converts her thoughts into an agreed upon language. She then speaks the words using the
sounds and inflections of spoken language that convey the message. Her friend listens to the description and decodes the sounds to
understand the message he received.
Message Signal Signal Message
Message » Encoder | p| Transmitter » Transmission » Receiver »| Decoder |» | Message

## Bagian 15

<!-- 2026-11-25 19:41:30 -->

Click each button for an analogy and a network example of message encoding.
Analogy Network
Analogy
Imagine a person calls a friend to discuss the details of a beautiful sunset. Click Play in the figure to view an animation of message
encoding.
To communicate the message, she converts her thoughts into an agreed upon language. She then speaks the words using the
sounds and inflections of spoken language that convey the message. Her friend listens to the description and decodes the sounds to
understand the message he received.
Message Signal Signal Message
Message » Encoder » Transmitter » Transmission » Receiver >» Decoder >
Source Medium Destination
"The
Channel"
rs Pa
8

## Bagian 16

<!-- 2026-11-25 19:41:33 -->

Click each button for an analogy and a network example of message encoding.
Analogy ee
Network
Click Play in the figure to view an animation of message encoding also occurs in computer communication.
Encoding between hosts must be in an appropriate format for the medium. Messages sent across the network are first converted
into bits by the sending host. Each bit is encoded into a pattern of voltages on copper wires, infrared light in optical fibers, or
microwaves for wireless systems. The destination host receives and decodes the signals to interpret the message.
Message Signal Signal Message
Message » Encoder > Transmitter » Transmission » Receiver » Decoder >»
Source Medium ) Destination
"The
Channel"
BN

## Bagian 17

<!-- 2026-11-25 19:41:40 -->

3.1.7 Message Formatting and Encapsulation
When a message is sent from source to destination, it must use a specific format or structure. Message formats depend on the type of
message and the channel that is used to deliver the message.
Click each button for an analogy and a network example of message formatting and encapsulation.
Analogy Network
Analogy
A common example of reguiring the correct format in human communications is when sending a letter. Click Play in the figure to
view an animation of formatting and encapsulating a letter.
An envelope has the address of the sender and receiver, each located at the proper place on the envelope. If the destination address
and formatting are not correct, the letter is not delivered.
The process of placing one message format (the letter) inside another message format (the envelope) is called encapsulation. De-
encapsulation occurs when the process is reversed by the recipient and the letter is removed from the envelope.

## Bagian 18

<!-- 2026-11-25 19:41:47 -->

Click each button for an analogy and a network example of message formatting and encapsulation.
Analogy Network
Network
Similar to sending a letter, a message that is sent over a computer network follows specific format rules for it to be delivered and
processed.
Internet Protocol (IP) is a protocol with a similar function to the envelope example. In the figure, the fields of the Internet Protocol
version 6 (IPv6) packet identify the source of the packet and its destination. IP is responsible for sending a message from the
message source to destination over one or more networks.
Note: The fields of the IPv6 packet are discussed in detail in another module.

| Byte 1 Byte 2 Byte 3 Byte 4

ar | —_ —S | S_| SE | Sa —

40 Bytes

## Bagian 19

<!-- 2026-11-25 19:41:50 -->

Network
Similar to sending a letter, a message that is sent over a computer network follows specific format rules for it to be delivered and
processed.
Internet Protocol (IP) is a protocol with a similar function to the envelope example. In the figure, the fields of the Internet Protocol
version 6 (IPv6) packet identify the source of the packet and its destination. IP is responsible for sending a message from the
message source to destination over one or more networks.
Note: The fields of the IPv6 packet are discussed in detail in another module.

| Byte 1 | Byte 2 | Byte 3 | Byte 4 |

ts ee | —

Source IP Address
SS. 1
Destination IP Address

## Bagian 20

<!-- 2026-11-25 19:41:55 -->

3.1.8 Message Size

Another rule of communication is message size.

Click each button for an analogy and a network example of message size.
Analogy Network
Analogy
Click Play in the figure to view an animation of message size in face-to-face communications.
When people communicate with each other, the messages that they send are usually broken into smaller parts or sentences. These
sentences are limited in size to what the receiving person can process at one time, as shown in the figure. It also makes it easier for
the receiver to read and comprehend.

## Bagian 21

<!-- 2026-11-25 19:41:59 -->

Click each button for an analogy and a network example of message size.
Kwon
Analogy
Click Play in the figure to view an animation of message size in face-to-face communications.
When people communicate with each other, the messages that they send are usually broken into smaller parts or sentences. These
sentences are limited in size to what the receiving person can process at one time, as shown in the figure. It also makes it easier for
the receiver to read and comprehend.
e 2.
e a
. | .

## Bagian 22

<!-- 2026-11-25 19:42:03 -->

be ee ee eee ee ea alah “ee NA Ai
Analogy
Network
Likewise, when a long message is sent from one host to another over a network, it is necessary to break the message into smaller
pieces, as shown in Figure 2. The rules that govern the size of the pieces, or frames, communicated across the network are very
strict. They can also be different, depending on the channel used. Frames that are too long or too short are not delivered.
The size restrictions of frames require the source host to break a long message into individual pieces that meet both the minimum
and maximum size requirements. The long message will be sent in separate frames, with each frame containing a piece of the
original message. Each frame will also have its own addressing information. At the receiving host, the individual pieces of the
message are reconstructed into the original message.
En

## Bagian 23

<!-- 2026-11-25 19:42:37 -->

00 METE mv ee ee ee a Ge tata Be Ta ARA ee ee
3.1.9 Message Timing
Message timing is also very important in network communications. Message timing includes the following:

- Flow Control - This is the process of managing the rate of data transmission. Flow control defines how much information can be
  sent and the speed at which it can be delivered. For example, if one person speaks too quickly, it may be difficult for the receiver to
  hear and understand the message. In network communication, there are network protocols used by the source and destination
  devices to negotiate and manage the flow of information.

- Response Timeout - If a person asks a question and does not hear a response within an acceptable amount of time, the person
  assumes that no answer is coming and reacts accordingly. The person may repeat the question or instead, may go on with the
  conversation. Hosts on the network use network protocols that specify how long to wait for responses and what action to take if a
  response timeout occurs.

+« Access method - This determines when someone can send a message. Click Play in the figure to see an animation of two people
talking at the same time, then a “collision of information" occurs, and it is necessary for the two to back off and start again.
Likewise, when a device wants to transmit on a wireless LAN, it is necessary for the WLAN network interface card (NIC) to
determine whether the wireless medium is available.

## Bagian 24

<!-- 2026-11-25 19:42:44 -->

3.1.10 Message Delivery Options
A message can be delivered in different ways.
Click each button for an analogy and a network example of message delivery options.
Analogy Network
Analogy
Sometimes, a person wants to communicate information to a single individual. At other times, the person may need to send
information to a group of people at the same time, or even to all people in the same area.
Click the unicast, multicast, and broadcast buttons in the figure for an example of each.

## Bagian 25

<!-- 2026-11-25 19:42:49 -->

Click each button for an analogy and a network example of message delivery options.
Analogy Network
Network
Network communications has similar delivery options to communicate. As shown in the figure, there three types of data
communications include:

- Unicast - Information is being transmitted to a single end device.
- Multicast - Information is being transmitted to a one or more end devices.
- Broadcast - Information is being transmitted to all end devices.
  Click the unicast, multicast, and broadcast buttons in the figure for an example of each.
  Note: The multicast animation is indicating the destination devices. By default, a switch will send multicast packets out all ports
  except the incoming port. However, only the hosts that are part of the multicast group will process the packet.
  =

## Bagian 26

<!-- 2026-11-25 19:43:13 -->

3.1.11 A Note About the Node Icon
Networking documents and topologies often represent networking and end devices using a node icon. Nodes are typically represented
as a circle. The figure shows a comparison of the three different delivery options using node icons instead of computer icons.

## Bagian 27

<!-- 2026-11-25 19:43:29 -->

EL EY ABC ee ASIN Tas Jae. Te

Question 1
What is the process of converting information into the proper form for transmission?

O \_ Formatting

O \_ Encapsulation

O \_ Encoding

1 of 4 Questions
Skip All Skip Question Submit

## Bagian 28

<!-- 2026-11-25 19:43:48 -->

EL EY ABC ee ASIN Tas Jae. Te
< lal & >
Question 2
Which step of the communication process is concerned with properly identifying the address of the sender and receiver?
O _ Formatting
O _ Encoding
O \_ Encapsulation
2 of 4 Questions
Skip All Skip Question Submit

## Bagian 29

<!-- 2026-11-25 19:44:05 -->

< fa) fe B >

Question 3
Which three are components of message timing? (Choose three.)

0 Access method

oO Sequence numbers

OO Flow control

CJ) Response timeout

CU) Retransmit time

3 of 4 Questions
Skip All Skip Question Submit

## Bagian 30

<!-- 2026-11-25 19:44:21 -->

LL MI Bi II aU IG JE Re aa “EP SETIA
K Jail {a2} jas ae >
Question 4
Which delivery method is used to transmit information to one or more end devices, but not all devices on the network?
O \_ Broadcast
O Multicast
O Unicast
4 of 4 Questions
Skip All Skip Question Submit

## Bagian 31

<!-- 2026-11-25 19:44:34 -->

\_. Bo ER) Ee BWR CSS IE AN Eee | ee eee OE
< (ar) [a2] (as) Kan) Me >
Question 3
Which three are components of message timing? (Choose three.)
Access method
| x Sequence numbers N
| Y Flow control N
| Y Response timeout N
Retransmit time

## Bagian 32

<!-- 2026-11-25 19:44:43 -->

1 | ? -

1. It } 1... v2 (| |
   | a?) 8, 0 ve $ —X
   ) ft “a si : | 8, di hd 1
   < @ >
   Question 1
   What is the process of converting information into the proper form for transmission?
   O _ Formatting
   | © _ Encapsulation ,
   O \_ Encoding
   1 of 4 Questions

## Bagian 33

<!-- 2026-11-25 19:44:58 -->

LN Bo ED) Ee aa aa See IE na —
< (an) Kam) (as) (oa) MERASA >
Question 3
Which three are components of message timing? (Choose three.)
Response timeout
| Y Flow control N
| x Sequence numbers N
| x Retransmit time N
Access method

## Bagian 34

<!-- 2026-11-25 19:45:15 -->

KN i i EE /T— “mt. —
< la) (ol & ?
Ouestion 3
Which three are components of message timing? (Choose three.)
oO Sequence numbers
| mM Access method N
| mM Flow control N
| mM Response timeout N
CU) Retransmit time
3 of 4 Questions
Skip All Skip Question Submit

## Bagian 35

<!-- 2026-11-25 19:45:21 -->

\_. Bo ER) Ee BWR CSS IE AN Eee | ee eee OE
« (on) (az (as) (as) MAN >
100%

You have scored 100%.

Congratulations, you have passed the exam.

## Bagian 36

<!-- 2026-11-25 19:45:27 -->

3.2.1 Network Protocol Overview
You know that for end devices to be able to communicate over a network, each device must abide by the same set of rules. These rules
are called protocols and they have many functions in a network. This topic gives you a overview of network protocols.
Network protocols define a common format and set of rules for exchanging messages between devices. Protocols are implemented by
end devices and intermediary devices in software, hardware, or both. Each network protocol has its own function, format, and rules for
communications.
The table lists the various types of protocols that are needed to enable communications across one or more networks.
Protocol Type Description
Network Protocols enable two or more devices to communicate over one or more networks. The Ethernet family
Communications of technologies involves a variety of protocols such as IP, Transmission Control Protocol (TCP),
Protocols HyperText Transfer Protocol (HTTP), and many more.
Network Security Protocols secure data to provide authentication, data integrity, and data encryption. Examples of secure
Dratacale nratacale include Serure Shell (SSH) Seriure Sarkete | aver (SSI) and Tranenart | aver Securitw (TIS)

## Bagian 37

<!-- 2026-11-25 19:45:30 -->

3.2.1 Network Protocol Overview
You know that for end devices to be able to communicate over a network, each device must abide by the same set of rules. These rules
are called protocols and they have many functions in a network. This topic gives you a overview of network protocols.
Network protocols define a common format and set of rules for exchanging messages between devices. Protocols are implemented by
end devices and intermediary devices in software, hardware, or both. Each network protocol has its own function, format, and rules for
communications.
The table lists the various types of protocols that are needed to enable communications across one or more networks.
Protocol Type Description
Network Protocols enable two or more devices to communicate over one or more networks. The Ethernet family
Communications of technologies involves a variety of protocols such as IP, Transmission Control Protocol (TCP),
Protocols HyperText Transfer Protocol (HTTP), and many more.
Network Security Protocols secure data to provide authentication, data integrity, and data encryption. Examples of secure
Protocols protocols include Secure Shell (SSH), Secure Sockets Layer (SSL), and Transport Layer Security (TLS).
Protocols enable routers to exchange route information, compare path information, and then to select
Routing Protocols the best path to the destination network. Examples of routing protocols include Open Shortest Path First
(OSPF) and Border Gateway Protocol (BGP).

## Bagian 38

<!-- 2026-11-25 19:45:41 -->

Network Protocols enable two or more devices to communicate over one or more networks. The Ethernet family
Communications of technologies involves a variety of protocols such as IP Transmission Control Protocol (TCP),
Protocols HyperText Transfer Protocol (HTTP), and many more.
Network Security Protocols secure data to provide authentication, data integrity, and data encryption. Examples of secure
Protocols protocols include Secure Shell (SSH), Secure Sockets Layer (SSL), and Transport Layer Security (TLS).
Protocols enable routers to exchange route information, compare path information, and then to select
Routing Protocols the best path to the destination network. Examples of routing protocols include Open Shortest Path First
(OSPF) and Border Gateway Protocol (BGP).
Senicallincoa Protocols are used for the automatic detection of devices or services. Examples of service discovery
Protocsis ti protocols include Dynamic Host Configuration Protocol (DHCP) which discovers services for IP address
allocation, and Domain Name System (DNS) which is used to perform name-to-IP address translation.
7 1 \ ‘ ‘ sy ama, s. >
N f A | “3 - ir
| | | — ? & - ma NG , 2
J | ‘ ye = - - ~~ <=. 1 .
| / ‘ 1 PU ala = : eer > » “— x 3
4 | . + \ . Li . : - -
Cfo es Ta « “& by, 4 f :

> 3 1. : x | ,

## Bagian 39

<!-- 2026-11-25 19:45:44 -->

3.2.2 Network Protocol Functions
Network communication protocols are responsible for a variety of functions necessary for network communications between end devices.
For example, in the figure how does the computer send a message, across several network devices, to the server?
at
| will send this message across | can forward this message | can accept this message
hoe nohaor! ing an IDuA hecause nderstand the IPv4 aa - nia nd IDA

## Bagian 40

<!-- 2026-11-25 19:45:51 -->

For example, in the figure how does the computer send a message, across several network devices, to the server?
Tn
| will send this message across | can forward this message | can accept this message
the network using an IPv4 because | understand the IPv4 because | understand IPv4.
header. header.
Computers and network devices use agreed-upon protocols to communicate. The table lists the functions of these protocols.
Function Description

## Bagian 41

<!-- 2026-11-25 19:45:54 -->

Computers and network devices use agreed-upon protocols to communicate. The table lists the functions of these protocols.
Function Description
Adiirossin This identifies the sender and the intended receiver of the message using a defined addressing scheme.
9 Examples of protocols that provide addressing include Ethernet, IPv4, and IPv6.

Reliability This function provides guaranteed delivery mechanisms in case messages are lost or corrupted in transit. TCP
provides guaranteed delivery.

Flow contro! This function ensures that data flows at an efficient rate between two communicating devices. TCP provides flow
control services.
This function uniquely labels each transmitted segment of data. The receiving device uses the sequencing

Sequencing information to reassemble the information correctly. This is useful if the data segments are lost, delayed or
received out-of-order. TCP provides sequencing services.

Eor Detection This function is used to determine if data became corrupted during transmission. Various protocols that provide
error detection include Ethernet, IPv4, IPv6, and TCP.

Nan This function contains information used for process-to-process communications between network applications.

Application . .

interface For example, when accessing a web page, HTTP or HTTPS protocols are used to communicate between the
client and server web processes.

## Bagian 42

<!-- 2026-11-25 19:46:00 -->

3.2.3 Protocol Interaction
A message sent over a computer network typically reguires the use of several protocols, each one with its own functions and format. The
figure shows some common network protocols that are used when a device sends a request to a web server for its web page.
HTTP
TCP
IP

## Bagian 43

<!-- 2026-11-25 19:46:14 -->

IP
Ethernet
The protocols in the figure are described as follows:

- Hypertext Transfer Protocol (HTTP) - This protocol governs the way a web server and a web client interact. HTTP defines the content and formatting of the
  requests and responses that are exchanged between the client and server. Both the client and the web server software implement HTTP as part of the
  application. HTTP relies on other protocols to govern how the messages are transported between the client and server.

* Transmission Control Protocol (TCP) - This protocol manages the individual conversations. TCP is responsible for guaranteeing the reliable delivery of the
  information and managing flow control between the end devices.

- Intemet Protocol (IP) - This protocol is responsible for delivering messages from the sender to the receiver. IP is used by routers to forward the messages
  across multiple networks.

- Ethernet- This protocol is responsible for the delivery of messages from one NIC to another NIC on the same Ethernet local area network (LAN).

\| « | g N , ‘ = =
{ ! i | \ 1 1 , NX —\_~ .
; f i h . MT 4

" “3 - E 7
t i -- M3 5

; + | na -. = < — \_ j

Y . ~ a 2 > a Fs Saree Dn "3 - . A
Cb yx P \* je & é “
" ‘ + . . ”~
( sp : , ’ © -. Y, a | PA y

> » \. ' ;
> PN be “a

## Bagian 44

<!-- 2026-11-25 19:46:20 -->

EL EY ABC ANA ANN Ta Je. ea
« @ >
Question 1
BGP and OSPF are examples of which type of protocol?
O Routing
O Network communication
O Service discovery
O \_ Network security
1 of 4 Questions
Skip All Skip Question Submit

## Bagian 45

<!-- 2026-11-25 19:46:30 -->

EL EY ABC ANA ANN Ta Je. ea
< al & >
Question 2
Which two protocols are service discovery protocols? (Choose two.)
oO TCP
oO DNS
oO SSH
oO DHCP
2 of 4 Questions
Skip All Skip Question Submit

## Bagian 46

<!-- 2026-11-25 19:46:34 -->

II EY banana AAN Tan ee eee
K fail {a 3, >
Question 3
What is the purpose of the sequencing function in network communication?
O To uniquely label transmitted segments of data for proper reassembly by the receiver
O To guarantee delivery of data
©O Toensure data flows at an efficient rate between sender and receiver
O To determine if data is corrupted during transmission
3 of 4 Questions
Skip All Skip Question Submit

## Bagian 47

<!-- 2026-11-25 19:46:49 -->

EL EY ABC ANA ANN Ta Je. ea
K {ar {a2} (as cy >
Question 4
This protocol is responsible for guaranteeing the reliable delivery of information.
O IP
O HTTP
O cp
O Ethernet
4 of 4 Questions
Skip All Skip Question Submit

## Bagian 48

<!-- 2026-11-25 19:47:01 -->

< \_ResutPage >
Question 1
BGP and OSPF are examples of which type of protocol?
Routing
Service discovery
Network security

## Bagian 49

<!-- 2026-11-25 19:47:08 -->

| . =.
< @ >
Question 1
BGP and OSPF are examples of which type of protocol?
O Service discovery
O _ Network security
O _ Network communication
O \_ Routing
1 of 4 Questions
Skip All Skip Question Submit

## Bagian 50

<!-- 2026-11-25 19:47:16 -->

< al & >

Question 2
Which two protocols are service discovery protocols? (Choose two.)

oO DNS

oO SSH

oO DHCP

oO TCP

2 of 4 Questions
Skip All Skip Question Submit

## Bagian 51

<!-- 2026-11-25 19:47:26 -->

Bea ’ ‘ |
K fail {a >
Question 3
What is the purpose of the sequencing function in network communication?
O To uniquely label transmitted segments of data for proper reassembly by the receiver
O To ensure data flows at an efficient rate between sender and receiver
O To guarantee delivery of data
O To determine if data is corrupted during transmission
3 of 4 Questions
Skip All Skip Question Submit
