---
tags:
  - CLI
---

```shell
cry0l1t3@htb[~]$ ls

Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
```

## options

### `-l`

> Use a long listing format

```shell
cry0l1t3@htb[~]$ ls -l

total 32
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:37 Desktop
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:34 Documents
<SNIP>
```

- `drwxr-xr-x`  : Type and permissions
- `2`	          : Number of hard links to the file/directory
- `cry0l1t3`    : Owner of the file/directory
- `htbacademy`  : Group owner of the file/directory
- `4096`        : Size of the file or the number of blocks used to store the directory information
- `Nov 13 17:37`: Date and time
- `Desktop`     : Directory name

###  `-a` `--all`

> Do not ignore entries starting with `.` 

```shell
cry0l1t3@htb[~]$ ls -la
      
total 403188
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:37 .bash_history
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:37 .bashrc
...SNIP...
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:37 Desktop
drwxr-xr-x 2 cry0l1t3 htbacademy 4096 Nov 13 17:34 Documents
```

### `-i` `--inode`

> Print the index number of each file