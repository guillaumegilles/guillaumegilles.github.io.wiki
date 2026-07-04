Containers (The Rooms Inside the Apartment)
A container is a lightweight, isolated environment that runs a single application and all the necessary components to support it. Instead of bringing a whole separate operating system, a container borrows the core of the existing system by running on the kernel, which is the part of an operating system that communicates with the hardware and manages resources such as memory and running programs.

Because containers share this kernel, they start quickly and use fewer resources than full virtual machines, but it also means they must match the host system’s type. For example, you can’t run a Windows container on a Linux machine.

Containers behave like small, self-contained spaces because:

They package the application and its dependencies (libraries, tools, versions).
They share the host’s operating system, so they start almost instantly.
They remain isolated from each other, so a misbehaving container doesn’t affect the others.
They can run consistently on any machine, making them perfect for development, testing, and scalable deployments.
The easiest way to deploy containers in a VM is using Docker.
Docker is an open-source software platform that simplifies the process of building, deploying, and running applications using containerization.

The image below illustrates the relationship between Hypervisors, VMs, and containers:

![](assets/contianer.png)

In summary, VMs provide the “full apartment” with maximum separation and flexibility, while containers offer lightweight “rooms” ideal for scalable, fast-deploying applications.

[[docker]] is a perfect example of container