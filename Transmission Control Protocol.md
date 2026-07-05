---
tags:
  - Protocols
aliases:
  - TCP
---

> 📇 **Anki** · Big-Fat-Deck · #Network

## **T**ransmission **C**ontrol **P**rotocol
  
> Offers **reliable**, connection-oriented transmission with error recovery,meaning that a connection between a client and a server must be established before data can be sent. The server must be in a listening state awaiting connection requests from clients. TCP Ensures reliable data transmission through error checking and recovery, operating at the [[Networking#4. Transport layer]]. It establishes a connection between sender and receiver to guarantee the delivery of data in the correct order.

Let's begin with TCP. The Transmission Control Protocol (TCP). Potentially hinted by the name, this protocol is designed with reliability and guarantee in mind. This protocol reserves a constant connection between the two devices for the amount of time it takes for the data to be sent and received.

Not only this, but TCP incorporates error checking into its design. Error checking is how TCP can guarantee that data sent from the small chunks in the session layer (layer 5) has then been received and reassembled in the same order.

Let's summarise the advantages and disadvantages of TCP in the table below:

Advantages of TCP 
Disadvantages of TCP
Guarantees the accuracy of data.
Requires a reliable connection between the two devices. If one small chunk of data is not received, then the entire chunk of data cannot be used.
Capable of synchronising two devices to prevent each other from being flooded with data.
A slow connection can bottleneck another device as the connection will be reserved on the receiving computer the whole time.
Performs a lot more processes for reliability.
TCP is significantly slower than UDP because more work has to be done by the devices using this protocol.

TCP is used for situations such as file sharing, internet browsing or sending an email. This usage is because these services require the data to be accurate and complete (no good having half a file!).

In the diagram below, we can see how a picture of a cat is broken down into small pieces of data (known as [[packets]]) from the "webserver", where the "computer" re-constructs the picture of the cat into the correct order.

![](assets/tcp.svg)