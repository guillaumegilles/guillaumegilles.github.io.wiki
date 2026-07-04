# help

Another useful resource to get help if we have issues to understand a
long command is: [explainshell.com](https://explainshell.com/)

### `man`

`man` command displays the manual pages for commands and provides
detailed information about their usage.

```sh
sk3kC00n@htb[/htb]$ man <tool>
```

### `help`

```sh
sk3kC00n@htb[/htb]$ <tool> --help
```

Some tools or commands like `curl` provide a short version of help by
using `-h` instead of `--help`:

```sh
sk3kC00n@htb[/htb]$ <tool> -h
```

### `apropos`

```sh
sk3kC00n@htb[/htb]$ apropos <keyword>
```

Another tool that can be useful in the beginning is `apropos`. Each
manual page has a short description available within it. This tool
searches the descriptions for instances of a given keyword.

```sh
sk3kC00n@htb[/htb]$ apropos sudo

sudo (8)             - execute a command as another user
sudo.conf (5)        - configuration for sudo front end
sudo_plugin (8)      - Sudo Plugin API
sudo_root (8)        - How to run administrative commands
sudoedit (8)         - execute a command as another user
sudoers (5)          - default sudo security policy plugin
sudoreplay (8)       - replay sudo session logs
visudo (8)           - edit the sudoers file
```

