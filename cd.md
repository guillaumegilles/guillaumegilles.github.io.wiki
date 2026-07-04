---
tags:
  - CLI
---

To walk through the filesystem, we can use: cd <directory>. For example: cd Documents, and this will change our directory to Documents, as shown below

## `cd ..`

> To go "back" one level, we will use the command cd .., as shown below:

```shell
ubuntu@tryhackme:~/Documents$ cd ..
ubuntu@tryhackme:~$ pwd
/home/ubuntu
```

## Absolute path

```shell
cry0l1t3@htb[~]$ cd /dev/shm
  
cry0l1t3@htb[/dev/shm]$
```

## Relative path

```shell
```

## `cd -`

> To quickly jump back to the directory we were last in.

```shell
cry0l1t3@htb[/dev/shm]$ cd -
  
cry0l1t3@htb[~]$
```