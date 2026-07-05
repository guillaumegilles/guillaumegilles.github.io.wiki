---
tags:
  - CLI
---

> 📇 **Anki** · Big-Fat-Deck · #CLI

In real-world environments, you’ll often need to check disk usage or available space, especially before running tools or analyzing logs. A simple command for readable output is: `df -h`.

```shell
ubuntu@tryhackme:~$ df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        --G   12G   --G  17% /
tmpfs           1.9G     0  1.9G   0% /dev/shm
tmpfs           774M  1.2M  773M   1% /run
tmpfs           5.0M     0  5.0M   0% /run/lock
tmpfs           387M  192K  387M   1% /run/user/1000
tmpfs           387M  172K  387M   1% /run/user/114
```

The `-h` means "human readable"; it shows sizes like 2G or 500M instead of long bytes-only numbers.

Breakdown of the Information

- `/dev/root` is the main disk of the system with --G total, 12G used, <REDACTED>G free, and is 17% full.
- `tmpfs` entries are temporary filesystems stored in RAM, not on the physical disk.
- `/dev/shm` is a shared memory area with 1.9G available and 0 used.
- `/run/user/114` is similar temporary storage for another system user, also 387M total and mostly empty.