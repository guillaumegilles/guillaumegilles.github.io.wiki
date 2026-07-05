---
title: "`netstat`"
description : |
  command-line network utility to display network connection for TCP, routing
  tables, etc.
---

> 📇 **Anki** · Big-Fat-Deck · #CLI #Network

Displays active TCP connections, ports on which the computer is listening,
Ethernet statistics, the IP routing table, IPv4 statistics (for the IP, ICMP,
TCP, and UDP protocols), and IPv6 statistics (for the IPv6, ICMPv6, TCP over
IPv6, and UDP over IPv6 protocols). Used without parameters, this command
displays active TCP connections.

::: {.callout-important}
This command is available only if the Internet Protocol (TCP/IP) protocol is
installed as a component in the properties of a network adapter in Network Connections.
:::

```sh
netstat -rn
```

## Parameters

| Parameters | Description |
| ---------- | ----------- |
| `-a`       | Displays all active TCP connections and the TCP and UDP ports on which the computer is listening |

