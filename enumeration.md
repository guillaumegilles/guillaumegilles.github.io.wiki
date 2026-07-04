---
title: "🗃️ Enumeration"
#description: 
#image:
---

## Sevice Scanning

The first thing you need to do is identify the operating system and any available
services that might be running. A service is an application running on a computer
that performs some useful function for other users or computers. We call these
specialized machines that host these useful services "servers" instead of
workstations, allowing users to interact with and consume these various services.

Often a service will look to identify itself by displaying a banner once a 
connection is initiated. [Nmap](./Cheatsheets/nmap.qmd) will attempt to grab
the banners if the syntax `nmap -sV --script=banner <target>` is specified.

::: {.callout-note}
#### How does Nmap determine the service running on the port?
  Nmap uses a `port-services` database of well-known services in order
to determine the service running on a particular port. It later also
sends some service-specific requests to that port to determine the
service version & any additional information about it. Thus, Nmap is
mostly but not always correct about the service info for a particular
port.
:::




## Web Enumeration

When performing service scanning, we will often run into web service running on
[ports](./port.qmd) 80 (HTTP) and 443 (HTTP). **Webservers** host web applications
(sometimes more than 1) which often provide a considerable attack surface and a
very high-value target during a penetration test. Proper web enumeration is critical,
especially when an organization is not exposing many services or those services
are appropriately patched.

### Directory & DNS Enumeration

Navigating web pages and clicking all the available links may reveal some data,
but most of web pages are not accessible by manually cliking his way over the web.
It is a good practice to search for any hidden _folders_ that are not intended for
public access. **Directory busting** is a brute-force technique to automatically 
search hidden web folders or pages. A great tool for this, is [GoBuster](./Cheatsheets/gobuster.qmd).

SecLists = https://github.com/danielmiessler/SecLists

### Banner Grabbing / Web Server Headers

In the last section, we discussed banner grabbing for general purposes. Web server headers provide a good picture of what is hosted on a web server. They can reveal the specific application framework in use, the authentication options, and whether the server is missing essential security options or has been misconfigured. We can use cURL to retrieve server header information from the command line. cURL is another essential addition to our penetration testing toolkit, and familiarity with its many options is encouraged.

  ```sh
  sk3kC00n@htb[/htb]$ curl -IL https://www.inlanefreight.com

  HTTP/1.1 200 OK
  Date: Fri, 18 Dec 2020 22:24:05 GMT
  Server: Apache/2.4.29 (Ubuntu)
  Link: <https://www.inlanefreight.com/index.php/wp-json/>; rel="https://api.w.org/"
  Link: <https://www.inlanefreight.com/>; rel=shortlink
  Content-Type: text/html; charset=UTF-8
  ```

### EyeWitness

Another handy tool is [EyeWitness](https://github.com/RedSiege/EyeWitness), which can be used to take screenshots of target web applications, fingerprint them, and identify possible default credentials.

### Whatweb

We can extract the version of web servers, supporting frameworks, and applications using the command-line tool whatweb. This information can help us pinpoint the technologies in use and begin to search for potential vulnerabilities.

  ```sh
  $ whatweb 10.10.10.121

  http://10.10.10.121 [200 OK] Apache[2.4.41], Country[RESERVED][ZZ], Email[license@php.net], HTTPServer[Ubuntu Linux][Apache/2.4.41 (Ubuntu)], IP[10.10.10.121], Title[PHP 7.4.3 - phpinfo()]
  ```

Whatweb is a handy tool and contains much functionality to automate web application enumeration across a network.

  ```sh
  sk3kC00n@htb[/htb]$ whatweb --no-errors 10.10.10.0/24

  http://10.10.10.11 [200 OK] Country[RESERVED][ZZ], HTTPServer[nginx/1.14.1], IP[10.10.10.11], PoweredBy[Red,nginx], Title[Test Page for the Nginx HTTP Server on Red Hat Enterprise Linux], nginx[1.14.1]
  http://10.10.10.100 [200 OK] Apache[2.4.41], Country[RESERVED][ZZ], HTTPServer[Ubuntu Linux][Apache/2.4.41 (Ubuntu)], IP[10.10.10.100], Title[File Sharing Service]
  http://10.10.10.121 [200 OK] Apache[2.4.41], Country[RESERVED][ZZ], Email[license@php.net], HTTPServer[Ubuntu Linux][Apache/2.4.41 (Ubuntu)], IP[10.10.10.121], Title[PHP 7.4.3 - phpinfo()]
  http://10.10.10.247 [200 OK] Bootstrap, Country[RESERVED][ZZ], Email[contact@cross-fit.htb], Frame, HTML5, HTTPServer[OpenBSD httpd], IP[10.10.10.247], JQuery[3.3.1], PHP[7.4.12], Script, Title[Fine Wines], X-Powered-By[PHP/7.4.12], X-UA-Compatible[ie=edge]
  ```

### Certificates

SSL/TLS certificates are another potentially valuable source of information if HTTPS is in use. Browsing to https://10.10.10.121/ and viewing the certificate reveals the details below, including the email address and company name. These could potentially be used to conduct a phishing attack if this is within the scope of an assessment.

### Robots.txt

It is common for websites to contain a robots.txt file, whose purpose is to instruct search engine web crawlers such as Googlebot which resources can and cannot be accessed for indexing. The robots.txt file can provide valuable information such as the location of private files and admin pages. In this case, we see that the robots.txt file contains two disallowed entries.

Navigating to http://10.10.10.121/private in a browser reveals a HTB admin login page.

### Source Code

It is also worth checking the source code for any web pages we come across. We can hit [CTRL + U] to bring up the source code window in a browser. This example reveals a developer comment containing credentials for a test account, which could be used to log in to the website.

### https://www.wappalyzer.com/
