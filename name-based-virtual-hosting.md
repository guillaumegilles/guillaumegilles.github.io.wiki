- Name-Based Virtual Hosting is a method for hosting multiple domain
  names (with separate handling of each name) on a single server. This
  allows one server to share its ressources, such as memory and
  processor cycles, without requiring all the services to be used by the
  same hostname. The web server checks the domain names provided in the
  `host` header field of the [[http]] request and sends a response
  according to that. The `etc/hosts` file is used to resolve a hostname
  into an IP address and thus we will need to add an entry in the
  `etc/hosts` file for domain to enable the browser to resolve the address
  for `unika.htb`.
  ```shell
  echo "10.129.128.223 unika.htb" | sudo tee -a /etc/hosts
  ```