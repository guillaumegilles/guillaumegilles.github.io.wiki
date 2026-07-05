---
title: "`gobuster`"
description: |
  Gobuster is a tool used to brute-force: URIs (directories and files) in web
  sites, DNS subdomains (with wildcard support), Virtual Host names on target
  web servers, Open Amazon S3 buckets, Open Google Cloud buckets and TFTP servers.
image: ../assets/gobuster.svg
---

> 📇 **Anki** · Big-Fat-Deck · #Cybersecurity

Gobuster is a tool used to brute-force: URIs (directories and files) in web
sites, DNS subdomains (with wildcard support), Virtual Host names on target web
servers, Open Amazon S3 buckets, Open Google Cloud buckets and TFTP servers.

Gobuster is useful for pentesters, ethical hackers and forensics experts. It
also can be used for security tests.

Installed size: 9.04 MB
How to install: sudo apt install gobuster

## Directories (and files) Brute-forcing 

- `dir`: specify you ar using the directory bursting (_brute-froce_) mode.
- `-u`: specify the targeted IP adress.
- `http://10.10.10.121/`: target ip adress.
- `-w`: specify a wordlist, a collection of common directory names that are
  typically used for websites.
- `/usr/share/seclists/Discoveryry/Web-Content/common.txt`: wordlist, like
  [SecLists](./seclists.qmd) located on your local mahcine.

  ```sh
  $ gobuster dir -u http://10.10.10.121/ -w /usr/share/seclists/Discovery/Web-Content/common.txt
  
  ===============================================================
  Gobuster v3.0.1
  by OJ Reeves (@TheColonial) & Christian Mehlmauer (@_FireFart_)
  ===============================================================
  [+] Url:            http://10.10.10.121/
  [+] Threads:        10
  [+] Wordlist:       /usr/share/seclists/Discovery/Web-Content/common.txt
  [+] Status codes:   200,204,301,302,307,401,403
  [+] User Agent:     gobuster/3.0.1
  [+] Timeout:        10s
  ===============================================================
  2020/12/11 21:47:25 Starting gobuster
  ===============================================================
  /.hta (Status: 403)
  /.htpasswd (Status: 403)
  /.htaccess (Status: 403)
  /index.php (Status: 200)
  /server-status (Status: 403)
  /wordpress (Status: 301)
  ===============================================================
  2020/12/11 21:47:46 Finished
  ===============================================================
  ```

GoBuster makes several attempts to the targeted IP adress using the [HTTP](./http.qmd)
GET method to request web pages from the web sever with different URL variations:

  ```sh
  GET http://{target_IP}/kittens
  GET http://{target_IP}/admin.php
  GET http://{target_IP}/home
  GET http://{target_IP}/login
  ```

### HTTP Status

- `200` reveals that the resource's request was successful.
- `403` indicates that we are forbidden to access the resource.
- `301` indicates that we are being redirected, which is not a failure case.

## DNS subdomain enumeration

  ```sh
  gobuster dns -do example.com -w /path/to/wordlist.txt  
  ```

---

https://github.com/OJ/gobuster

[Kali tool](https://www.kali.org/tools/gobuster/)
