---
title: "MySQL"
#description:
#image:
---

## Installing

  ```sh
  $ sudo apt install mysql*
  ```

## Connecting to MySQL service

- `-h`: connect to host
- `-u`: for log in if not current user

  ```sh
  mysql -h {target_IP} -u root
  ```

## Commands

- `SHOW database;`             : print out the databases we can accees
- `USE {database_name};`       : Set to use the database named _{database_name}_
- `SHOW tables;`               : Prints out the avalaible tables inside the current database
- `SELECT * FROM {table_name};`: Prints out all the data from the table _{table_name}_