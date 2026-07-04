---
tags:
  - OS
---

## History

### 1970 - Unix Operating System

Ken Thompson and Dennis Ritchie, whom both worked for AT&T, released the Unix operating system in 1970

### 1977 - Berkeley Software Distribution (BSD)

The Berkeley Software Distribution (BSD) was released in 1977, but since it contained the Unix code owned by AT&T, a resulting lawsuit limited the development of BSD.

### 1983 - GNU 

Richard Stallman started the GNU project in 1983. His goal was to create a free Unix-like operating system, and part of his work resulted in the GNU General Public License (GPL) being created.

### 1991 - Linux

At first, Linux was a personal project started in 1991 by a Finnish student named Linus Torvalds. His goal was to create a new, free operating system kernel. Over the years, the Linux kernel has gone from a small number of files written in C under licensing that prohibited commercial distribution to the latest version with over 23 million source code lines (comments excluded), licensed under the GNU General Public License v2.

## Philosophy

1. **Everything is a file**
  > All configuration files are stored in one or more text files.
2. **Small, single purpose programs**
  > Linux offers many different tool, design to perform one task well.
3. **Ability to chain program together**
  > These single pupose programs can be combined to achieve more complex tasks.
4. **Avoid captive UI**
  > Linux is designed to worl mainly in the shell (i.e. _terminal_) giving users greater control over the OS.
5. **Configuration data stored in a text file**
  > An example of such a file is the `etc/passwd` file, which stores all users registered on the system.

## Components

- **Bootloader**: a piece of code that runs to guide  the booting process to start the operating system. Ex: [GNU GRUB](https://www.gnu.org/software/grub/)
- **Os Kernel**: the kernel is the main component of an operating system. It manages the ressources for system's I/O devices at the hardware level.
- **Daemons**: background services are called _daemons_ in Linux. Their purpose is to ensure that key functions such as scheduling, printing, and multimedia are working correctly. These small programs load after we booted or log into the computer.
- **OS Shell**: operating system or command language interpretrer (also know as command line) is the interface between the OS and the user. It allows the user to tell the OS what to do. Ex: Bash, zsh, fish...
- **Graphics server**: a graphical sub-system (server) called "X" or "X-server" that allows graphical programs to run locally or remotely on the X-windowing system.
- **Window Manager**: also know as graphical user interface (GUI).
- **Utilities**: applications or utilities are programs that performs particular functions for the user or another program.

## Linux File System

Linux OS is structured in a tree-like hierarchy know as the [Filesystem Hierarchy System](https://www.pathname.com/fhs/).

```sh
tree /
```

- `/`: **root** is a top-level directory containing all of the files
  required to boot the OS before other filesystems are mounted, as well
  as the files required to boot the other filesystems.
- `/bin`: contains essential command binaries.
- `/boot`: consists of the static bootloader, kernel executable, and
  files required to boot the Linux OS.
- `/dev`: contains device files to facilitate access to every hardware
  device attached to the system.
- `/etc`: local system configuration files. Configuration files for  installed applications may be saved here as well.
- `/home`: each user on the system has a subdirectory here for storage.
  The home directory for a user is marked with a tilde, `~` and is the
  default folder when we log in.
- `/lib`: shared library files that are required for system boot.
- `/media`: external removable media devices such as USB drives are
  mounted here.
- `/mnt`: temporary mount point for regular filesystems.
- `/opt`: optional files such as third-party tools can be saved here.
- `/root`: home directory for the root user.
- `/sbin`: contains executable used for system administrators (binary
  system files).
- `/tmp`: OS and applications use this directory to store temporary
  files. This directory is generally cleared upon system boot and may
  be deleted at other times without any warning.
- `/usr`: contains executables, libraries, man files, etc.
- `/var`: contains variable data files such as log files, email in-boxes
  web application related files, cron files, and more.

> Linux [kernel modules](kernel.qmd) _drivers_ are stored in the
> `modules`directory, `lib/modules/$(uname -r)` where $(uname -r)
> return the linux kernel version.

to list modules inside `kernel/drivers`:
```shell
ls /lib/modules/$(uname -r)/kernel/drivers/
```

---

## PS1

Linux prompt is stored inside **PS1** shell variable.

## Setting up a Linux machine

https://academy.hackthebox.com/module/87/section/882

