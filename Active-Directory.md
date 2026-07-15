# Active Directory

Active Directory is a repository for [[Windows Domain]].

> [!IMPORTANT]
> Servers running *active directory* services is know as a **Domain Controller**.

## Active Directory Domain Server (AD DS)

AD DS acts as a catalogue that holds the information of all of the *objects* that
exist on your network. These *objets* are called [security principals](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-principals),
meaning they can be authenticated by the domain and can be assign privileges over
**ressources** like files or printers. In other words, **security principals** are
*objects* that interact on ressources inside the network. They can be: users,
groups, machines, printers, shares, etc.

### Users

Users are one of the most common *object* types in Active Directory. Users can represent two types of entities:

  1. **People**

  Users will generally represent persons in your organisation that need to access the network, like employes.

  1. **Services**

  Users can also represent services, like IIS or MSSQL. Every single service requires a user to run, but service users are different from *regular* users as they will only have privileges needed to run their specific service.

### Machines

Another types of Active Directory *objects* are machines. Every computers that joins the AD the Active Directory domain, a machine object will be created. Machines are also considered "security principals" and are assigned an account just as any regular user. This account has somewhat limited rights within the domain itself.

> [!NOTE]
> Machine Account passwords are automatically rotated out and are generally comprised of 120 random characters.

Identifying machine accounts is relatively easy. They follow a specific naming scheme. The machine account name is the computer's name followed by a dollar sign. For example, a machine named DC01 will have a machine account called DC01$.

### Security Groups

Several groups are created by default in a domain that can be used to grant specific privileges to users. As an example, here are some of the most important groups in a domain:

Security Group | Description
-- | --
Domain Admins | Users of this group have administrative privileges over the entire domain. By default, they can administer any computer on the domain, including the DCs.
Server Operators | Users in this group can administer Domain Controllers. They cannot change any administrative group memberships.
Backup Operators | Users in this group are allowed to access any file, ignoring their permissions. They are used to perform backups of data on computers.
Account Operators | Users in this group can create or modify other accounts in the domain.
Domain Users | Includes all existing user accounts in the domain.
Domain Computers | Includes all existing computers in the domain.
Domain Controllers | Includes all existing DCs on the domain.

## How to configure

To configure, you need to log inot the **Domain Controller** and run `Active Directory Users and Computers` application.

### Organizational Units

Organizational units are containers to classify and users and machines. They are mainly used to dine a set of users with similar privilege.

Windows created default organizationa units:

- **Builtin**: Contains default groups available to any Windows host.
- **Computers**: Any machine joining the network will be put here by default. You can move them if needed.
- **Domain Controllers**: Default OU that contains the DCs in your network.
- **Users: Default users and groups that apply to a domain-wide context.
Managed Service Accounts: Holds accounts used by services in your Windows domain.

### Security Groups vs Organizational Units

You are probably wondering why we have both groups and OUs. While both are used to classify users and computers, their purposes are entirely different:

- OUs are handy for applying policies to users and computers, which include specific configurations that pertain to sets of users depending on their particular role in the enterprise. Remember, a user can only be a member of a single OU at a time, as it wouldn't make sense to try to apply two different sets of policies to a single user.
- Security Groups, on the other hand, are used to grant permissions over resources. For example, you will use groups if you want to allow some users to access a shared folder or network printer. A user can be a part of many groups, which is needed to grant access to multiple resources.

### Deleting Users and Organizatinal Units

To prevent accidental deletion, By default, OUs are protected against accidental deletion. To delete the OU, we need to enable the Advanced Features in the View menu:

1. right click on the OU
2. select `Advanced Features`
3. then right click on the OU
4. select ``Proprities
5. in `Object` panel
6. uncheck `[x] Protect object from accidental deletion`

### Delegation

You can grant some users with specific privileges, for example IT department employees, to perform advanced actions on organizational units without the need a Domain Administration to step in.

1. right-click over an OU,
2. select `Delegate Control...`
