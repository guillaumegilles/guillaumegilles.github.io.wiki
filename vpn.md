> 📇 **Anki** · Big-Fat-Deck · #Network

A Virtual Private Network (or **VPN** for short) is a technology that allows devices on separate networks to communicate securely by creating a dedicated path between each other over the Internet (known as a **tunnel**). It is a secured communications channel over shared public networks to connect to a private network (i.e., an employee remotely connecting to their company's corporate network from their home). VPNs provide a degree of privacy and security by encrypting communications over the channel to prevent eavesdropping and access to data traversing the channel.

![](assets/vpn.svg)

  - Network #1 (Office #1)
  - Network #2 (Office #2)
  - Network #3 (Two devices connected via a VPN)

The devices connected on Network #3 are still a part of Network #1 and Network #2 but also form together to create a private network (Network #3) that only devices that are connected via this VPN can communicate over.

## Pros

1. **Allows networks in different geographical locations to be connected**
  For example, a business with multiple offices will find VPNs beneficial, as it means that resources like servers/infrastructure can be accessed from another office.
2. **Offers privacy**
  VPN technology uses encryption to protect data. This means that it can only be understood between the devices it was being sent from and is destined for, meaning the data isn't vulnerable to sniffing.

  This encryption is useful in places with public WiFi, where no encryption is provided by the network. You can use a VPN to protect your traffic from being viewed by other people.
3. **Offers anonymity**
  Journalists and activists depend upon VPNs to safely report on global issues in countries where freedom of speech is controlled.

  Usually, your traffic can be viewed by your ISP and other intermediaries and, therefore, tracked. 

  The level of anonymity a VPN provides is only as much as how other devices on the network respect privacy. For example, a VPN that logs all of your data/history is essentially the same as not using a VPN in this regard.

VPN technology has improved over the years. Let's explore some existing VPN technologies below:

## PPP: point-to-point protocol

This technology is used by PPTP (explained below) to allow for authentication and provide encryption of data. VPNs work by using a private key and public certificate (similar to [[ssh]]). A private key & certificate must match for you to connect.

This technology is not capable of leaving a network by itself (non-routable).

## PPTP

The Point-to-Point Tunneling Protocol (PPTP) is the technology that allows the data from PPP to travel and leave a network. 

PPTP is very easy to set up and is supported by most devices. It is, however, weakly encrypted in comparison to alternatives

## IPSec

Internet Protocol Security (IPsec) encrypts data using the existing Internet Protocol [[ip]] framework.

IPSec is difficult to set up in comparison to alternatives; however, if successful, it boasts strong encryption and is also supported on many devices.

---

There are two types of VPN, a client-based VPN and a SSL VPN.

## Client-based VPN

## SSL VPN

SSL VPN uses the web-browser as a VPN client.
