---
title: "Telnet"
description: |
  Client-server application protocol that provides acces to remote terminals of
  remote system.
---

> 📇 **Anki** · Big-Fat-Deck · #Network

Telnet is a client-server application protocol that provides access to virtual
terminals of remote systems on local area networks or the Internet. Bound,
by default, to [port](./port.qmd) `23/tcp`. It is a protocol for bidirectional
8-bit communications. Its main goal was to connect terminal devices and
terminal-oriented processes.

## Connecting to Telnet

  ```sh
  $ telnet {targert_IP}
  ```

Connection requests through telnet are configured with username (_login_)/password
combinations for increased security.

## `telnet` Commands

Inside telnet’s virtual terminal, you can use regular terminal commands.

- [`ls`](./Cheatsheets/ls.qmd): list all files and directories.
- [`get`](../Cheatsheets/get.qmd): download files on your host machine.
