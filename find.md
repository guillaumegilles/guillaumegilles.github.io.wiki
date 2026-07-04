---
tags:
  - CLI
---

As the name suggests, this built-in utility is used to locate files within the file system. Here's a simple version of the command: `find <starting_point> -name <filename>`.

```shell
ubuntu@tryhackme:~$ find ~ -name mission_brief.txt
/<REDACTED-PATH>/mission_brief.txt
```
Please note that this may take a moment, as Linux will check every folder inside your home directory. If the file exists, Linux will print the full path to it. The above result shows that the command has successfully located the file and provided us with its complete path, allowing us to navigate and read the file's content.

## Filter Results

Besides the function to find files and folders, this tool also contains the function to filter the results

```shell
sk3kC00n@htb[/htb]$ find <location> <options>
```

```shell
sk3kC00n@htb[/htb]$ find / -type f -name *.conf -user root -size +20k -newermt 2020-03-03 -exec ls -al {} \; 2>/dev/null

-rw-r--r-- 1 root root 136392 Apr 25 20:29 /usr/src/linux-headers-5.5.0-1parrot1-amd64/include/config/auto.conf
-rw-r--r-- 1 root root 82290 Apr 25 20:29 /usr/src/linux-headers-5.5.0-1parrot1-amd64/include/config/tristate.conf
-rw-r--r-- 1 root root 95813 May  7 14:33 /usr/share/metasploit-framework/data/jtr/repeats32.conf
-rw-r--r-- 1 root root 60346 May  7 14:33 /usr/share/metasploit-framework/data/jtr/dynamic.conf
-rw-r--r-- 1 root root 96249 May  7 14:33 /usr/share/metasploit-framework/data/jtr/dumb32.conf
-rw-r--r-- 1 root root 54755 May  7 14:33 /usr/share/metasploit-framework/data/jtr/repeats16.conf
...SNIP...
```

## Options

### `-type f`

> Hereby, we define the type of the searched object. In this case, 'f' stands for 'file'.

### `-name *.conf`

> With '-name', we indicate the name of the file we are looking for. The asterisk (*) stands for 'all' files with the '.conf' extension.

### `-user root`

> This option filters all files whose owner is the root user.

### `-size +20k`

> We can then filter all the located files and specify that we only want to see the files that are larger than 20 KiB.

### `-newermt 2020-03-03`

> With this option, we set the date. Only files newer than the specified date will be presented.

### `-exec ls -al {} \;`

> This option executes the specified command, using the curly brackets as placeholders for each result. The backslash escapes the next character from being interpreted by the shell because otherwise, the semicolon would terminate the command and not reach the redirection.

### `2>/dev/null`

>This is a STDERR redirection to the 'null device', which we will come back to in the next section. This redirection ensures that no errors are displayed in the terminal. This redirection must not be an option of the 'find' command. 