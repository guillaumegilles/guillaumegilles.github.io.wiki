---
title: "💉 SQL Injection"
description: |
  Exploiting web pages that use `SQL statement` that retrieve and strore user
  input data
#image:
---

> 📇 **Anki** · Big-Fat-Deck · #Cybersecurity

[SQL injection](https://owasp.org/Top10/A03_2021-Injection/) rank third in the
[OWASP top 10 web vulnerabilities](https://owasp.org/www-project-top-ten/).

> Injection slides down to the third position. 94% of the applications were
> tested for some form of injection with a max incidence rate of 19%, an average
> incidence rate of 3%, and 274k occurrences. Notable Common Weakness Enumerations
> (CWEs) included are CWE-79: Cross-site Scripting, CWE-89: SQL Injection, and
> CWE-73: External Control of File Name or Path.

## SQL Service

An excellent example of SQL in web application typically operates at the log-in
process. Each time a user wants to log in, the web application sends a request
to a SQL database with user input, typically username and password. SQL service
compare these inputs with stored data for that specifi user. If it matches an
entry, SQL service reports back to the web application with a green light to go.
The web application can then log in the user and let him access restricted web-
pages.

```{mermaid}
flowchart TD
    SQL Service --> Databases
    Databases --> tables
    tables --> Columns
    tables --> Rows
```

### SQL Injection Protection

- input validation
- parameterized queries
- stored procedures
- implementing a web application firewall (WAF) on the perimeter of the server's
  network