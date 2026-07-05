> 📇 **Anki** · Big-Fat-Deck · #Network

Ports are virtual points where network connections begin and end. They are software-based and managed by the host operating system. It functions at the **Layer 3** of the [[osi-model]]. Ports are associated with a specific process or service and allow computers to differentiate between different traffic types (SSH traffic flows to a different port than web requests to access a website even though the access requests are sent over the same network connection).

A port can be thought of as a window or door on a house (the house being a remote system), if a window or door is left open or not locked correctly, we can often gain unauthorized access to a home. This is similar in computing.

Each port is assigned a number, and many are standardized across all network-connected devices (though a service can be configured to run on a non-standard port). For example, [[http]] messages (website traffic) typically go to port `80`, while [[https]] messages go to port `443` unless configured otherwise. We will encounter web applications running on non-standard ports but typically find them on ports `80` and `443`. Port numbers allow us to access specific services or applications running on target devices. At a very high level, ports help computers understand how to handle the various types of data they receive.

## TCP and UDP
  
There are two categories of ports, [[Transmission Control Protocol]] and [[udp]]. There are $65,535$ `TCP` ports and $65,535$ different `UDP` ports, each denoted by a number. Port numbers range from `0` to `65535`, and it is divided into **three main categories**, each serving a specific function.

### Well-Known Ports (0-1023)

Well-known ports, numbered from 0 to 1023, are reserved for common and universally recognized services and protocols, as standardized and managed by the [Internet Assigned Numbers Authority (IANA)](https://www.iana.org/).

https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml


### Registered Ports (1024-49151)

Registered ports, which range from 1024 to 49151, are not as strictly regulated as well-known ports but are still registered and assigned to specific services by the Internet Assigned Numbers Authority (IANA). These ports are commonly used for external services that users might install on a device. For instance, many database services, such as Microsoft SQL Server, use port 1433. Software companies frequently register a port for their applications to ensure that their software consistently uses the same port on any system. This registration helps in managing network traffic and preventing portconflicts across different applications.

### Dynamic/Private Ports (49152-65535)

Dynamic or private ports, also known as ephemeral ports, range from 49152 to 65535 and are typically used by client applications to send and receive data from servers, such as when a web browser connects to a server on the internet. These ports are called dynamic because they are not fixed; rather, they can be randomly selected by the client's operating system as needed for each session. Generally used for temporary communication sessions, these ports are closed once the interaction ends. Additionally, dynamic ports can be assigned to custom server applications, often those handling short-term connections.

## Most common ports

Port numbers range from $1$ to $65,535$, with the range of well-known ports $1$ to $1,023$ being reserved for privileged services. Port $0$ is a reserved port in [[Networking#TCP/IP model]] networking and is not used in TCP or UDP messages. If anything attempts to bind to port 0 (such as a service), it will bind to the next available port above port 1,024 because port 0 is treated as a "wild card" port. Some of the most well-known TCP and UDP ports are listed below:

- `21`       = [[FTP]]
- `22/tcp`   = [[ssh]]
- `23/tcp`   = [[telnet]]
- `80/tcp`   = [[http]]
- `443/tcp`  = HTTPS
- `445`      = [[SMB]]
- `3389/tcp` = [[RPD]]
- `3389/udp` = [[RPD]]
- `5985/tcp` = [[winrm]]

Protocol	Port Number	Description
File Transfer Protocol (FTP)	21	This protocol is used by a file-sharing application built on a client-server model, meaning you can download files from a central location.
Secure Shell (SSH)	22	This protocol is used to securely login to systems via a text-based interface for management.
HyperText Transfer Protocol (HTTP)	80	This protocol powers the World Wide Web (WWW)! Your browser uses this to download text, images and videos of web pages.
HyperText Transfer Protocol Secure (HTTPS) 	443	This protocol does the exact same as above; however, securely using encryption.
Server Message Block (SMB)	445	This protocol is similar to the File Transfer Protocol (FTP); however, as well as files, SMB allows you to share devices like printers.
Remote Desktop Protocol (RDP)	3389	This protocol is a secure means of logging in to a system using a visual desktop interface (as opposed to the text-based limitations of the SSH protocol).

## Port Forwarding

Port forwarding is an essential component in connecting applications and services to the [[internet]]. Without port forwarding, applications and services such as web servers are only available to devices within the same direct network.

Take the network below as an example. Within this network, the server with an IP address of "192.168.1.10" runs a webserver on port 80. Only the two other computers on this network will be able to access it (this is known as an intranet).

![](assets/port-forwarding-1.svg)

If the administrator wanted the website to be accessible to the public (using the Internet), they would have to implement port forwarding, like in the diagram below:

![](assets/port-forwarding-2.svg)

With this design, Network #2 will now be able to access the webserver running on Network #1 using the public IP address of Network #1 (82.62.51.70).

It is easy to confuse port forwarding with the behaviours of a [[firewall]]. However, at this stage, just understand that port forwarding opens specific ports (recall how packets work). In comparison, firewalls determine if traffic can travel across these ports (even if these ports are open by port forwarding).

Port forwarding is configured at the [[router]] of a network.