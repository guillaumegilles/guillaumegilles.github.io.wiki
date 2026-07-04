---
title: "MongoDB"
#description:
#image:
---

MongoDB is a _document-oriented_ NoSQL [](../database.qmd). Instead of using
tables and rows like in traditionnal relational databases, MongoDB, uses
collection of documents consisting of key-value pairs. A single collection can
contain multiple documents

```{mermaid}
flowchart TD
    MongoDB --> Collection1
    MongoDB --> Collection2
    MongoDB --> Collection3
    Collection1 --> Document1
    Collection1 --> Document2
    Collection2 --> Document1
    Collection2 --> Document2
    Collection3 --> Document1
    Collection3 --> Document2
```

## Connecting to MongoDB Database

Using [Mongosh](https://www.mongodb.com/docs/mongodb-shell/):

  ```sh
  mongosh mongodb://{target_IP}:{PORT}
  ```

## Navigating inside a MongoDB

1. **List** databases on the MongoDb server:

  ```sh
  show dbs;
  ```

2. **Selecting** a database on the MongoDb server (for example, `pix` is the
   database you want to select):

  ```sh
  use pix;
  ```

3. **List** collections stored in the selected database:

  ```sh
  show collections;
  ```

4. **Dump** collection's content:

  ```sh
  db.{collection_name}.find();
  ```
