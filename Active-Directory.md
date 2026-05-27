> Active Directory is a repository for [[Windows Domain]].

## Active Directory Domain Server (AD DS)

AD DS acts as a catalogue that holds the information of all of the *objects* that exist on your network.

These *objets* can be: users, groups, machines, printers, shares, etc.

### Users

Users are one of the most common *object* types in Active Directory. They are one the *objects* known as [security principals](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-principals), meaning they can be authenticated by the domain and can be assign privileges over **ressources** like files or printers. In other words, **security principals** are *objects* that interact on ressources  inside the network.

Users can represent two types of entities:

1. **People**

  Users will generally represent persons in your organisation that need to access the network, like employes.

2. **Services**

  Users can also represent services, like IIS or MSSQL. Every single service requires a user to run, but service users are different from *regular* users as they will only have privileges needed to run their specific service.

### Machines

Another types of Active Directory *objects* are machines. Every computers that joins the AD

Servers running *active directory* services is know as a **Domain Controller**.