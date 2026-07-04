---
title: "Redis"
description: |
  Redis (REmote DIctionary Server) is an open-source advanced NoSQL key-value
  data store used as a database, cache, and message broker. The data is stored
  in a dictionary format having key-value pairs.
---

It is typically used for short term storage of data that needs fast retrieval.
Redis does backup data to hard drives to provide consistency.

## The server

Redis runs as server-side software so its core functionality is in its server
component. The server listens for connections from clients, programmatically
or through the command-line interface.

## The CLI
The command-line interface (CLI) is a powerful tool that gives you complete
access to Redis’s data and its functionalities if you are developing a software
or tool that needs to interact with it.

## Database

The database is stored in the server's RAM to enable fast data access. Redis
also writes the contents of the database to disk at varying intervals to persist
it as a backup, in case of failure.

## Installing `redis-cli`

Now, to be able to interact remotely with the Redis server, we need to download
the redis-cli utility. It can be downloaded using the following command :

  ```sh
  $ sudo apt insall redis-tools
  ```

Alternatively, we can also connect to the Redis server using the [netcat](./netcat.qmd)
utility, but we will be using redis-cli in this write-up as it is more convenient
to use.

### Connecting to REDIS host server

  ```sh
  $ redis-cli -h {target_IP}
  ```

## `reds-cli` Commands

- `info`: returns information and statistics about the Redis server.
- `select {database_index}`: select this Redis logical database.
- `keys *`: list all the keys present in the sected database.
- `get {key}`: view the values stored for a corresponding key.
- `exit`

