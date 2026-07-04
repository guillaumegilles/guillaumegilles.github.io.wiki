---
title: "Remote Desktop Protocol (RDP)"
description: |
  Proprietary protocol developed by Microsoft which provides a user with a
  graphical interface to connect to another computer over a network connection.
---

The user employs RDP client software for this purpose, while the other computer
must run RDP server software. RDP (Remote Desktop Protocol) operates on [ports](./port.qmd)
`3389/tcp` and `3389/udp`.

Tools such as [`xfreerdp`](./Cheatsheets/xfreerdp.qmd) are called `Remote
Desktop Tools`, despite being part of the `Remote Access` family. The reasoning
behind this is because the whole desktop can be remotely controlled by the
user initiating the connection, like one would if they were physically in the
room with the remote host, using its keyboard, mouse, and display to interact
with it, including the ability to view graphical content, controlling the
mouse pointer and keyboard input, easily interacting with the web browser, and
more.

