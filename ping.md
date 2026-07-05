---
tags:
  - Networking
---

> 📇 **Anki** · Big-Fat-Deck · #Network

Ping uses [[ICMP]] (Internet Control Message Protocol) [[packets]] to determine the performance of a connection between devices, for example, if the connection exists or is reliable.

The time taken for ICMP packets travelling between devices is measured by ping, such as in the screenshot below. This measuring is done using ICMP's echo packet and then ICMP's echo reply from the target device.

Pings can be performed against devices on a network, such as your home network or resources like websites. This tool can be easily used and comes installed on Operating Systems (OSs) such as Linux and Windows. The syntax to do a simple ping is ping IP address or website URL. Let's see this in action in the screenshot below.

Send an ICMP echo request to test our connection to the target?

## Syntaxe

```shell
ping <target_IP>
```

Pour arrêter le processus: `Ctrl` + `C` soit, dans le terminal: `^C`

## Options

- `-c` `count`: Stop after sending count ECHO_REQUEST packets. With deadline option, ping waits for count ECHO_REPLY packets, until the timeout expires.
