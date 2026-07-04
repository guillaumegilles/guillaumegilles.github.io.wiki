A hypervisor, also know as virtual machine monitor (VMM), is the core technology behind virtualization. It's the software that creates and manages virtual machines. It is a special piece of software that:

- Divides a physical computer into multiple virtual ones.
- Gives each virtual machine its own share of CPU, memory, and storage.
- Keeps everything isolated and safe.
- Manages the lifecycle of virtual machines (start, stop, pause, clone, delete).

Hypervisors have two main types of implementation, each of which is used for specific scenarios, from home labs to large data centers:

### Type 1

hypervisors run directly on the physical hardware, making them fast, efficient, and ideal for servers and professional environments.

### Type 2 

hypervisors run within an existing operating system, making them easier to install and ideal for learning, testing, or small setups.

Below is a table showing which use case is best suited to each hypervisor type. The use cases can run on both hypervisor types, but it's not the best approach given the main objectives of each.

| Use Case             | Type 1 |Type 2 |
|----------------------|--------|-------|
| Test Malicious Files |        | :x:   |
| Production Server    | :x:    |       | 
| Database Server      | :x:    |       |	 
| Software Testing     |        | :x:   |
| Kali Linux           |        | :x:   |
| Data Center          | :x:    |       |

When using virtualization to test malicious files, care should be taken to ensure that the host machine does not become infected by the malware being tested in the guest machine. One approach is to use different operating systems for the guest and host machines, or to isolate the guest machine so that it does not communicate with the host.
