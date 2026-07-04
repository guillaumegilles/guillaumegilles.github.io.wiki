---
title: "`rsync`"
description: |
  A versatile file copying tool famous for its delta-transfer algorithm, which
  reduces the amount of data sent over the network by sending only the
  differences between the source file and the existing file in the destination.
image: ./assets/rsync.png
---

The main stages of an `rsync` transfer are:

1. `rsync` establishes a connection to the remote host and spawn another `rsync`
   receiver process.
2. Sender and receiver processes compare what files have changed, i.e the **delta**.
3. What has changed gets updated on the remote host.

`rsync` can be misconfigured to allow anonymous log-in, which can be exploit to
access information stored on the host. 

## Connecting to `rsync`

   ```sh
   $ rsync [option] [user@]HOST::SRC [destination]
   ```

- `[option]` is rsync (_optional_) parameters.
- `[user@]` is an (_optional_) parameter to access remote machine with credentials.
- `HOST` is the IP adress of the remote server.
- `SRC` are files or directories to copy **from**.
- `[destination]` are (_optional_) files or directories to copy **to**.

An example with `--list-only` option:

   ```sh
   $ rsync --list-only {target_IP}::

   public       Anonymous Share
   ```

### Connecting to `public` directory

   ```sh
   $ rsync --list-only {target_IP}::public
   ```

## Copy/sync a file to a local machine

   ```sh
   $ rsync {target_IP}::public/flag.txt flag.txt
   ```
