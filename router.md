> 📇 **Anki** · Big-Fat-Deck · #Network

### Routers

It's a router's job to connect [[networking]] and pass data between them. It does this by using routing (hence the name router!).

Routing is the label given to the process of data travelling across networks. Routing involves creating a path between networks so that this data can be successfully delivered. Routers operate at **Layer 3** of the [[osi-model]]. They often feature an interactive interface (such as a website or a console) that allows an administrator to configure various rules such as port forwarding or firewalling.

Routing is useful when devices are connected by many paths, such as in the example diagram below.

![](assets/router.png)

Routers are dedicated devices and do not perform the same functions as switches.

We can see that Computer A's network is connected to the network of Computer B by two routers in the middle. The question is: what path will be taken? Different protocols will decide what path should be taken, but factors include:

- What path is the shortest?
- What path is the most reliable?
- Which path has the faster medium (e.g. copper or fibre)?

---

A router is an intermediary device that plays a hugely important role: the forwarding of data [[packets]] between networks, and ultimately directing internet traffic. Operating at the **Layer 3** of the [[osi-model]], routers read the network address information in data packets to determine their destinations. They use routing tables and routing protocols such as Open Shortest Path First (OSPF) or Border Gateway Protocol (BGP) to find the most efficient path for data to travel across interconnected networks, including the internet.
	  
They fulfill this role by examining incoming data packets and forwarding them toward their destinations, based on IP addresses. By connecting multiple networks, routers enable devices on different networks to communicate. They also manage network traffic by selecting optimal paths for data transmission, which helps prevent congestion—a process known as traffic management. Additionally, routers enhance security by incorporating features like firewalls and access control lists, protecting the network from unauthorized access and potential threats.