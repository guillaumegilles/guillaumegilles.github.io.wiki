# OSI

#network #protocols #fundamentals

Open Systems Interconnection (OSI) model is a conceptual framework that
standardizes the functions of a telecommunication or computing system into **7**
abstract layers. It helps vendors and developers to create **interoperable**
network devices and software.

At every individual layer that data travels through, specific processes take
place, and pieces of information are added to this data, which is what we'll
come to discuss in the upcoming tasks within this room. However, for now, we
only need to understand that this process is called **encapsulation** and what
the OSI model looks like in the diagram below:

```
          OSI MODEL
  ┌───┬─────────────────┬──────────────┐
  │ # │      Layer      │     Unit     │
  ├───┼─────────────────┼──────────────┤
  │ 7 │   Application   │              │
  │ 6 │   Presentation  │     Data     │
  │ 5 │     Session     │              │
  ├───┼─────────────────┼──────────────┤
  │ 4 │    Transport    │   Segments   │
  ├───┼─────────────────┼──────────────┤
  │ 3 │     Network     │    Packets   │
  ├───┼─────────────────┼──────────────┤
  │ 2 │    Data Link    │    Frames    │
  ├───┼─────────────────┼──────────────┤
  │ 1 │     Physical    │     Bits     │
  └───┴─────────────────┴──────────────┘
     Host layers (7-4)  ▲ encapsulation
     Media layers (3-1) ▼ decapsulation
```

### 1. Physical layer

This layer is one of the easiest layers to grasp. Put simply, this layer references the physical components of the hardware used in networking and is the lowest layer that you will find. Devices use electrical signals to transfer data between each other in a binary numbering system (1's and 0's).

For example, ethernet cables connecting devices.

First and lowest layer, it is responsible for transmitting raw bitstreams over
physical medium, including ethernet cables, hubs, repeaters, etc.

### 2. Data Link layer

The data link layer focuses on the physical addressing of the transmission. It receives a [[packets]] from the network layer (including the IP address for the remote computer) and adds in the physical MAC (Media Access Control) address of the receiving endpoint. Inside every network-enabled computer is a [[nic]] which comes with a unique MAC address to identify it.

Additionally, it’s also the job of the data link layer to present the data in a format suitable for transmission.

Provides node-to-node data transfer, a direct link between two physically
connected nodes. It ensures that data are transmitted with proper
synchronization, error detection, and correction. Switches and bridges operates
on this layer using [[mac]] addresses to identify.

### 3. Network layer

The third layer of the OSI model (network layer) is where the magic of routing & re-assembly of data takes place (from these small chunks to the larger chunk). Firstly, routing simply determines the most optimal path in which these chunks of data should be sent.

Whilst some protocols at this layer determine exactly what is the "optimal" path that data should take to reach a device, we should only know about their existence at this stage of the networking module. Briefly, these protocols include OSPF (Open Shortest Path First) and RIP (Routing Information Protocol). The factors that decide what route is taken is decided by the following:

What path is the shortest? I.e. has the least amount of devices that the packet needs to travel across.
What path is the most reliable? I.e. have packets been lost on that path before?
Which path has the faster physical connection? I.e. is one path using a copper connection (slower) or a fibre (considerably faster)?
At this layer, everything is dealt with via IP addresses such as 192.168.1.100. Devices such as routers capable of delivering packets using IP addresses are known as Layer 3 devices — because they are capable of working at the third layer of the OSI model.

The network layer handles packet forwarding, including the routing of packets
through different routes to reach the destination network. It is responsible
for logical addressing and path determination, ensuring data to reach the
correct destination across multiple networks. Routers operates on this layer
using [[ip]] addresses.

### 4. Transport layer

Layer 4 of the OSI model plays a vital part in transmitting data across a network and can be a little bit difficult to grasp. When data is sent between devices, it follows one of two different protocols that are decided based upon several factors:

The transport layer provides end-to-end communication services for application. It is responsible for the reliable (or unreliable) delivery of data, segmentation, reassembly of messages, flow control, and error checking. Protocols like [[Transmission Control Protocol]] and [[udp]] operates on this layer.

### 5. Session layer

Once data has been correctly translated or formatted from the presentation layer (layer 6), the session layer (layer 5) will begin to create and maintain the connection to other computer for which the data is destined. When a connection is established, a session is created. Whilst this connection is active, so is the session.

The session layer is also responsible for closing the connection if it hasn't been used in a while or if it is lost. Additionally, a session can contain "checkpoints," where if the data is lost, only the newest pieces of data are required to be sent, saving bandwidth.

What is worthy of noting is that sessions are unique — meaning that data cannot travel over different sessions, but in fact, only across each session instead.

The session layer manages sessions between applications. It establishes, maintains, and terminates connections allowing devices to hold ongoing communications known as sessions. This layer is essential for session checkpoints and recovery, ensuring data transfer to resume seamlessly after
interruptions. Protocols and [[api]] operates on this layer coordinating communication between systems and applications.

### 6. Presentation layer

Layer 6 of the OSI model is the layer in which standardisation starts to take place. Because software developers can develop any software such as an email client differently, the data still needs to be handled in the same way — no matter how the software works.

This layer acts as a translator for data to and from the application layer (layer 7). The receiving computer will also understand data sent to a computer in one format destined for in another format. For example, when you send an email, the other user may have another email client to you, but the contents of the email will still need to display the same.

Security features such as data encryption (like HTTPS when visiting a secure site) occur at this layer.

The presentation layer acts as _translator_ between the application layer and
network format. It handles data representation, ensuring that information sent
by the application layer of one system is readable by the application layer of
another. This include data encryption and decryption, data compression, and
converting data formats. Encryption protocols and data compression techniques
operates at his layer to secure and optimize data transmission.

### 7. Application layer

The application layer,  the topmost layer, provides network services directly
to end-user applications. It enables resource sharing, remote file access, and
other network services. Common protocols operating at this layer include
[[http]], [[File Transfer Protocol (FTP)]], [[smtp]], [[Domain Name System (DNS)]],
etc.

### OSI Model example

When sending a file over a network, several steps occur across different layers
of the network model. The process begins at the Application Layer, which
initiates the file transfer request. Following this, the Presentation Layer
encrypts the file to ensure its security during transmission. The Session Layer
then establishes a communication session with the receiving device. At the
Transport Layer, the file is broken down into segments to ensure error-free
transmission. The Network Layer takes over to determine the best route for
transferring the data across the network. Next, the Data Link Layer
encapsulates the data into frames, preparing it for node-to-node delivery.
Finally, the Physical Layer handles the actual transmission of bits over the
physical  medium, completing the process.
