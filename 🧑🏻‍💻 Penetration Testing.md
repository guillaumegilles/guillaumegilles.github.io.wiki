---
aliases:
  - Pentest
tags:
  - cybersecurity
---

## MITRE ATT&CK framework

### 1. Reconaissance
  
1. [Enumeration](wiki/enumeration.qmd)
2. [Public exploits](wiki/public-exploits.qmd)
3. Foothold
4. Start to record terminal activity with [script](./Cheatsheets/script.qmd)
  command using the format  `<date>-<start time>-<name>.log`

### [ping](Cheatsheets/ping.qmd) target
  
> Low-overhead method of reaching the target to get a response.

## 📠 Network-Pentesting

### [linux](linux.qmd)

### Information Gathering

#### Network Enumeration
  
1. Scan pour déterminer quels **ports** sont _ouverts_ avec [nmap](./Cheatsheets/nmap.qmd)
2. banner graing with [necat](./Cheatsheets/netcat.qmd) or [nmap](./Cheatsheets/nmap.qmd)

#### Web Enumeration

### Windows

## 🌐 WebApp-Pentesting
  
  
  ----
  
  1. Open a `.qmd` document for taking notes with [Neovim](./Cheatsheets/nvim.qmd)
- # Directory Tree
  
  ```sh
  /
  └─ Penetration-Testing
    │
   ├── Pre-Engagement
   │       └── ...
    ├── Network-Pentesting
   │       ├── Linux
   │       │   ├── Information-Gathering
   │       │   │   └── ...
   │       │   ├── Vulnerability-Assessment
    │       │   │   └── ...
    │       │   └── ...
    │       │       └── ...
    │       ├── Windows
    │       │   ├── Information-Gathering
    │       │   │   └── ...
    │       │   └── ...
    │       └── ...
    ├── WebApp-Pentesting
   │       └── ...
    ├── Social-Engineering
   │       └── ...
    ├── .......
   │       └── ...
    ├── Reporting
    │   └── ...
   └── Results
        └── ...
  ```
- https://academy.hackthebox.com/module/87/section/880
  
  ```sh
  /
  └── Penetration-Testing
  │
  ├── Pre-Engagement
  │       └── ...
  ├── Network-Pentesting
  │       ├── Linux
  │       │   ├── Information-Gathering
  │       │   └── ...
  │       │   ├── Vulnerability-Assessment
  │       │   │   └── ...
  │       │   ├── Exploitation
  │       │   │   └── ...
  │       │   ├── Post-Exploitation
  │       │   │   └── ...
  │       │   └── ...
  │       ├── Windows
  │       │   ├── Information-Gathering
  │       │   │   └── ...
  │       │   └── ...
  │       └── ...
  ├── WebApp-Pentesting
  │       └── ...
  ├── Social-Engineering
  │       └── ...
  ├── .......
  │       └── ...
  ├── Reporting
  │   └── ...
  └── Results
     └── ...
  ```
- https://academy.hackthebox.com/module/77/section/766
  
  ```sh
  Projects/
  └── Acme Company
    ├── EPT
    │   ├── evidence
    │   │   ├── credentials
    │   │   ├── data
    │   │   └── screenshots
    │   ├── logs
    │   ├── scans
    │   ├── scope
    │   └── tools
    └── IPT
        ├── evidence
        │   ├── credentials
        │   ├── data
        │   └── screenshots
        ├── logs
        ├── scans
        ├── scope
        └── tools
  ```