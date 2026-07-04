---
tgas:
  - CLI
  - CMD
---

ist the contents of the current directory using the command: `dir`

```shell
PS C:\Users\J814484> dir


    Répertoire : C:\Users\J814484


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        19/06/2025     18:39                .dbus-keyrings
d-----        07/11/2024     15:42                .ms-ad
d-----        25/11/2024     09:43                .vscode
d-r---        20/02/2024     08:38                3D Objects
d-r---        17/12/2024     08:38                Contacts
d-----        19/11/2024     16:09                Deploy_BDF
da----        09/04/2025     08:55                Documents
d-----        14/08/2025     10:28                Documents confidentiels (local)
d-----        10/03/2026     10:00                Documents privés (local)
d-r---        13/03/2026     11:32                Downloads
d-r---        17/12/2024     08:38                Favorites
dar---        20/02/2024     08:38                Links
d-r---        17/12/2024     08:38                Music
dar--l        13/03/2026     13:33                OneDrive - Banque de France
d-r---        17/12/2024     08:38                Saved Games
d-r---        17/12/2024     08:38                Searches
d-----        04/03/2024     14:05                TOSHIBA
d-r---        02/01/2026     16:01                Videos
```

## Options

### `/a`

> Some files and folders on Windows are marked as hidden, which means they don't appear in a normal listing. To show everything, including hidden items, run: dir /a

### `/s`

> Instead of guessing where the file is, let Windows search for it. Use the following command: `dir /s`, equivalent to [[find]]. The /s flag tells Windows to search all subfolders starting from your current directory and show you the full path if the file exists.