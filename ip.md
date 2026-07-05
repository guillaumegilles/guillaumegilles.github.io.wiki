---
tags:
  - protocols
---

> 📇 **Anki** · Big-Fat-Deck · #Network

## IP Addresses

Briefly, an IP address (or Internet Protocol) address can be used as a way of identifying a host on a network for a period of time, where that IP address can then be associated with another device without the IP address changing. First, let's split up precisely what an IP address is in the diagram below:

An IP address is a set of numbers that are divided into **four octets**. The value of each octet will summarise to be the IP address of the device on the network. This number is calculated through a technique known as IP addressing & [[subnetting]], but that is for another day. What's important to understand here is that IP addresses can change from device to device but cannot be active simultaneously more than once within the same network.

IP Addresses follow a set of standards known as protocols. These protocols are the backbone of networking and force many devices to communicate in the same language, which is something that we'll come onto another time. However, we should recall that devices can be on both a private and public network. Depending on where they are will determine what type of IP address they have: a public or private IP address.

A public address is used to identify the device on the Internet, whereas a private address is used to identify a device amongst other devices. Take the table & screenshot below as an example. Here we have two devices on a private network:


| Device name | IP Address | IP Address Type |
|-------------|------------|-----------------|
| DESKTOP-KJE57FD | 192.168.1.77 | Private   |
| DESKTOP-KJE57FD | 86.157.52.21 | Public    |
| CMNatic-PC      | 192.168.1.74 | Private   |
| CMNatic-PC      | 86.157.52.21 | Public    |

These two devices will be able to use their private IP addresses to communicate with each other. However, any data sent to the Internet from either of these devices will be identified by the same public IP address. Public IP addresses are given by your Internet Service Provider (or ISP) at a monthly fee (your bill!)


# Internet Protocol

Crucial for routing packets across network boundaries, functioning at the **Layer 3** of the [[osi-model]]. It handles the addressing and routing of packets to ensure they travel from the source to the destination across diverse networks. There are two versions of IP addresses:

### `IPv4`

Consist of a 32-bit address space, typically formatted as  four decimal numbers separated by dots, such as `192.168.1.1`. The original addressing scheme, offers a finite number of IP addresses (approximately $4.3$ billion). Although this might sound like a lot, the explosive growth of the internet has meant these addresses are in short supply. One solution to this insufficiency issue [[Network Address Translation (NAT)]] . The idea is that `NAT` allows multiple devices on a private network to share a single public IP address. This not only helps conserve the limited pool of public IP addresses but also adds a layer of security to the internal network.

#### Public IP

Addresses are globally unique identifiers assigned by Internet Service Providers (ISPs). Devices equipped with these IP addresses can be accessed from anywhere on the Internet, allowing them to communicate across the global network. For example, the IP address `8.8.8.8` is used for Google's DNS server, and `142.251.46.174` identifies one of Google’s web servers. These addresses ensure that devices can uniquely identify and reach each other over the internet.

#### Private IP

Addresses are designated for use within local networks such as homes, schools, and offices. These addresses are not _routable_ on the global internet, meaning packets sent to these addresses are not forwarded by internet backbone routers. Defined by [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918), common IPv4 private address ranges include 10.0.0.0 to 10.255.255.255, 172.16.0.0 to 172.31.255.255, and 192.168.0.0 to 192.168.255.255. This setup ensures that these private networks operate independently of the internet while facilitating internal communication and device connectivity.

**Private IP** addresses contribute to conserving **public IP** addresses. Using [[Network Address Translation (NAT)]], a local network can utilize private IP addresses while sharing a single public IP address, reducing the number of public IPs needed. This setup makes devices accessible from the internet without using multiple public addresses. Additionally, private IPs help secure the network by isolating internal devices from direct exposure to the internet, protecting them from potential external threats.

### `IPv6`

were developed to address the depletion of IPv4 addresses,  have a 128-bit address space and are formatted in eight groups of  four hexadecimal digits, an example being  `2001:0db8:85a3:0000:0000:8a2e:0370:7334`.

## How IP Addresses are Used in Network Communication

Routers use IP addresses to determine the optimal path for data to reach its intended destination across interconnected networks. Unlike [[mac]] addresses, which are permanently tied to the device's network interface card, IP addresses are more flexible; they can change and are assigned based on the network topology and policies.

## `ip` command line utility

shows or manipulates routing, network devices, interfaces and tunnels