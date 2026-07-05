---
title: "Sever Message Block (SMB)"
desription: |
  Server Message Block (SMB) is a communication protocol used to share files,
  printers, serial ports, and miscellaneous communications between nodes on a
  network.
---

> 📇 **Anki** · Big-Fat-Deck · #Cybersecurity

SMB (Server Message Block) is a prevalent protocol on Windows machines that
provides many vectors for vertical and lateral movement. Sensitive data, including
credentials, can be in network file shares, and some SMB versions may be vulnerable
to RCE exploits such as [EternalBlue](). It is crucial to enumerate this sizeable 
potential attack surface carefully.

During scanning, we will typically see [port](./port.qmd) `445/tcp` open on the target,
reserved for the SMB protocol. Usually, SMB runs at the Application or Presentation 
layers of the [OSI model](./networking.qmd). Due to this, it relies on lower-level
protocols for transport. The Transport layer protocol that Microsoft SMB Protocol
is most often used with is NetBIOS over TCP/IP (NBT). This is why, during scans,
we will most likely see both protocols with open ports running on the target.

## Connecting to SMB Session

Smbclient will attempt to connect to the remote host and check if there is any
authentication required. If there is, it will ask you for a password for your
local username. You should take note of this. If we do not specify a specific
username to smbclient when attempting to connect to the remote host, it will
just use your local machine's username. That is the one you are currently
logged into your Virtual Machine with. This is because SMB authentication
always requires a username, so by not giving it one explicitly to try to login
with, it will just have to pass your current local username to avoid throwing
an error with the protocol.

Nevertheless, let us use our local username since we do not know about any
remote usernames present on the target host that we could potentially log in
with. Next up, after that, we will be prompted for a password. This password 
is related to the username you input before. Hypothetically, if we were a 
legitimate remote user trying to log in to their resource, we would know our
username and password and log in normally to access our share. In this case,
we do not have such credentials, so what we will be trying to perform is any of
the following:

- Guest authentication
- Anonymous authentication

Any of these will result in us logging in without knowing a proper username/password
combination and seeing the files stored on the share. Let us proceed to try that.
We leave the password field blank, simplyhitting Enter to tell the script to
move along.

  ```sh
  smbclient -L <taet_IP>
  ```

- `-L` or `--list=HOST`: Get a list of shares available on a host

```sh
        Sharename       Type      Comment
        ---------       ----      -------
        ADMIN$          Disk      Remote Admin
        C$              Disk      Default share
        IPC$            IPC       Remote IPC
        WorkShares      Disk
```

- `ADMIN$` - Administrative shares are hidden network shares created by the
Windows NT family of operating systems that allow system administrators to
have remote access to every disk volume on a network-connected system. These
shares may not be permanently deleted but may be disabled.
- `C$` - Administrative share for the C:\ disk volume. This is where the
operating system is hosted.
- `IPC$` - The inter-process communication share. Used for inter-process
communication via named pipes and is not part of the file system.
- `WorkShares` - Custom share.

### Connect to a share

  ```sh
  smbclient \\\\{target_IP}\\WorkShares
  ```

Success! The WorkShares SMB share was poorly configured, allowing us to log in
without the appropriate credentials. We can see our terminal prompt changed to
`smb: \>`, letting us know that our shell is now interacting with the service.
We can use the help command to see what we can do within this shell.

  ```sh
  smb: \> help
  ```

`help` returns a list of command avalaible inside the smb shell.

---

[Nmap](./Cheatsheets/nmap#script.qmd) has many scripts for enumerating SMB, such
as [smb-os-discovery.nse](https://nmap.org/nsedoc/scripts/smb-os-discovery.html),
which will interact with the SMB service to extract the reported operating system version.  

```sh
sk3kC00n@htb[/htb]$ nmap --script smb-os-discovery.nse -p445 10.10.10.40

Starting Nmap 7.91 ( https://nmap.org ) at 2020-12-27 00:59 GMT
Nmap scan report for doctors.htb (10.10.10.40)
Host is up (0.022s latency).

PORT    STATE SERVICE
445/tcp open  microsoft-ds

Host script results:
| smb-os-discovery: 
|   OS: Windows 7 Professional 7601 Service Pack 1 (Windows 7 Professional 6.1)
|   OS CPE: cpe:/o:microsoft:windows_7::sp1:professional
|   Computer name: CEO-PC
|   NetBIOS computer name: CEO-PC\x00
|   Workgroup: WORKGROUP\x00
|_  System time: 2020-12-27T00:59:46+00:00

Nmap done: 1 IP address (1 host up) scanned in 2.71 seconds
```

In this case, the host runs a legacy Windows 7 OS, and we could conduct further
enumeration to confirm if it is vulnerable to EternalBlue.

## Shares

An SMB-enabled storage on the network is called a `share`. SMB allows users
and administrators to share folders and make them accessible remotely by
other users. Often these shares have files in them that contain
sensitive information such as passwords. A tool that can enumerate and interact
with SMB shares is **smbclient**. The `-L` flag specifies that we want to
retrieve a list of available shares on the remote host, while `-N` suppresses
the password prompt.

```sh
sk3kC00n@htb[/htb]$ smbclient -N -L \\\\10.129.42.253

	Sharename       Type      Comment
	---------       ----      -------
	print$          Disk      Printer Drivers
	users           Disk      
	IPC$            IPC       IPC Service (gs-svcscan server (Samba, Ubuntu))
SMB1 disabled -- no workgroup available
```

This reveals the non-default share users. Let us attempt to connect as the guest user.

```sh
sk3kC00n@htb[/htb]$ smbclient \\\\10.129.42.253\\users

Enter WORKGROUP\users's password: 
Try "help" to get a list of possible commands.

smb: \> ls
NT_STATUS_ACCESS_DENIED listing \*

smb: \> exit
```

The `ls` command resulted in an access denied message, indicating that guest
access is not permitted. Let us try again using credentials for the user bob
(bob:Welcome1).

```sh
sk3kC00n@htb[/htb]$ smbclient -U bob \\\\10.129.42.253\\users

Enter WORKGROUP\bob's password: 
Try "help" to get a list of possible commands.

smb: \> ls
  .                                   D        0  Thu Feb 25 16:42:23 2021
  ..                                  D        0  Thu Feb 25 15:05:31 2021
  bob                                 D        0  Thu Feb 25 16:42:23 2021

		4062912 blocks of size 1024. 1332480 blocks available
		
smb: \> cd bob

smb: \bob\> ls
  .                                   D        0  Thu Feb 25 16:42:23 2021
  ..                                  D        0  Thu Feb 25 16:42:23 2021
  passwords.txt                       N      156  Thu Feb 25 16:42:23 2021

		4062912 blocks of size 1024. 1332480 blocks available
		
smb: \bob\> get passwords.txt 
getting file \bob\passwords.txt of size 156 as passwords.txt (0.3 KiloBytes/sec) (average 0.3 KiloBytes/sec)
```

We successfully gained access to the users share using credentials and gained 
access to the interesting file passwords.txt, which can be downloaded with the
`get` command.

