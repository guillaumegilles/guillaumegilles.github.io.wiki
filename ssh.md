> 📇 **Anki** · Big-Fat-Deck · #CLI #Network

SSH is a network protocol that runs on [[port#22]] by default and provides users such as system administrators a secure way to access a computer remotely.

SSH can be configured with password authentication or passwordless using public-key authentication using an SSH public/private key pair. SSH can be used to remotely access systems on the same network, over the internet, facilitate connections to resources in other networks using port forwarding/proxying, and upload/download files to and from remote systems.

SSH uses public-key cryptography to verify the remote host's identity, and the communication model is based on the Client-Server architecture. The local host uses the server's public key to verify its identity before establishing the encrypted tunnel connection. Once the tunnel is established, symmetric encryption methods and hashing algorithms are used to ensure the confidentiality and integrity of the data being sent over the tunnel.

SSH uses a client-server model, connecting a user running an SSH client application such as OpenSSH to an SSH server. While attacking a box or during a real-world assessment, we often obtain cleartext credentials or an SSH private key that can be leveraged to connect directly to a system via SSH. An SSH connection is typically much more stable than a reverse shell connection and can often be used as a "jump host" to enumerate and attack other hosts in thenetwork, transfer tools, set up persistence, etc. If we obtain a set of credentials, we can use SSH to login remotely to the server by using the username@ the remote server IP, as follows:

```sh
$ ssh Bob@10.10.10.10

Bob@remotehost's password: *********

Bob@remotehost#
```

## Generate a SSH key

```sh
ssh-keygen -t ed25519 -f <ssh-key-name>-ssh
```

Where:

- `ssh-keygen`:
- `<ssh-key-name>`: is the name of a service you are using.

https://academy.hackthebox.com/module/87/section/904

