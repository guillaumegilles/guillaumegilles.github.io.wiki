---
tags:
  - CLI
---

> 📇 **Anki** · Big-Fat-Deck · #CLI

`uname` prints basic information information about the operating system name and system hardware.

## Options

### `-s`, `--kernel-name`

> Print the kernel name.

This is the **default** behavior when using `uname`

```shell
ubuntu@tryhackme:~$ uname -s
Linux
```

### `-a`, `--all`

> print all information about the machine in a specific order: kernel name, hostname, the kernel release, kernel version, machine hardware name, and operating system. The `-a` flag will omit `-p` (processor type) and `-i` (hardware platform) if they are unknown.

```shell
ubuntu@tryhackme:~$ uname -a
Linux tryhackme <REDACTED>-aws #17-Ubuntu SMP Mon Sep  2 13:48:07 UTC 2024 x86_64 x86_64 x86_64 GNU/Linux
```

This gives a full line of system information - great for understanding exactly what environment you're working in.

- **Linux**: The system is running the Linux kernel.
- **tryhackme**: The hostname (the computer’s name).
- **<REDACTED>-aws**: The kernel version installed on the machine.
- **x86_64**: The hardware platform (also 64-bit).
- **GNU/Linux**: The operating system type (Linux kernel + GNU tools).

### `-r`, `--kernel-release` 

> print the kernel release

Suppose we want to print out the kernel release to search for potential kernel exploits quickly. We can type `uname -r` to obtain this information.

```shell
cry0l1t3@htb[/htb]$ uname -r
4.15.0-99-generic
```