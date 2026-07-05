---
tags:
  - Protocols
aliases:
  - DHCP
---

> 📇 **Anki** · Big-Fat-Deck · #Network

**DHCP** simplifies network management by automatically assigning [[ip#Internet Protocol]] addresses, significantly reducing the administrative workload. This automation ensures that each device connected to the network receives a unique IP address, preventing conflicts and duplication of addresses. Furthermore, DHCP recycles IP addresses that are no longer in use when devices disconnect from the network, optimizing the available address pool.

## How DHCP Works

The DHCP process involves a series of interactions between the client (the device requesting an IP address) and the DHCP server (the service running on a network device that assigns IP addresses). This process is often referred to as **DORA**, an acronym for _Discover_, _Offer_, _Request_, and _Acknowledge_.

```mermaid
sequenceDiagram
    participant DHCP Cleient (PC) 
    participant DHCP Server
    DHCP Cleient (PC)->>DHCP Server: Hi Alice
    Alice->>Bob: Hi Bob
```

<https://academy.hackthebox.com/beta/module/289/section/3239>

### 1. Discover

When a device connects to the network, it broadcasts a DHCP Discover message to find available DHCP servers.

### 2. Offer

DHCP servers on the network receive the discover message and respond with a DHCP Offer message, proposing an IP address lease to the client.

### 3. Request

The client receives the offer and replies with a DHCP Request message, indicating that it accepts the offered IP address.

### 4. Acknowledge

The DHCP server sends a DHCP Acknowledge message, confirming that the client has been assigned the IP address. The client can now use the IP address to communicate on the network.

![](assets/dhcp.png)

IP addresses can be assigned either manually, by entering them physically into a device, or automatically and most commonly by using a DHCP (Dynamic Host Configuration Protocol) server. When a device connects to a network, if it has not already been manually assigned an IP address, it sends out a request (DHCP Discover) to see if any DHCP servers are on the network. The DHCP server then replies back with an IP address the device could use (DHCP Offer). The device then sends a reply confirming it wants the offered IP Address (DHCP Request), and then lastly, the DHCP server sends a reply acknowledging this has been completed, and the device can start using the IP Address (DHCP ACK).