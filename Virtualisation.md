Before the concept of virtualization, the rule of thumb in IT was:

> “One server = one application.”

In the early days, digital services were run on physical machines, and each machine typically had a single, clear purpose, such as hosting a website or storing data. As businesses added more services, they naturally increased the number of physical servers, and the “one job per box” approach became the standard for building reliable systems.

This meant that if a company wanted to run a website, a database, an email service, and an internal app, they would need separate physical servers for each one. The problems were obvious:

High cost: Buying multiple physical servers is expensive, not just the hardware, but also electricity, cooling, maintenance, and data center space.
Low utilization: Most applications don’t use the server’s full capacity. Many servers stayed at 5–20% usage, wasting CPU, memory, and storage resources.
Slow deployment: Setting up new physical servers could take days or weeks.
Hard to scale: If an application suddenly needed more resources, you often had to buy yet another server.
In short, companies were paying a lot for hardware that wasn’t being fully utilized.

The Need for Sharing Hardware Safely and Efficiently
Virtualization introduced a new idea:
“What if multiple applications could share the same physical server safely?”

A virtualization layer, called a hypervisor, was introduced to act as a referee between virtual machines and allow each virtual computer to behave independently, like a physical computer.

The Building Analogy
Imagine if one single person lives alone in an entire 10-floor building:

The person uses only one floor but must maintain the entire building: electricity, cleaning, water, and security.
Most of the building stays empty and wasted.
It’s expensive, inefficient, and unnecessary for his needs.
Now imagine dividing the building into separate apartments:

Each apartment has its own door, walls, kitchen, and privacy.
Different people can live independently without bothering each other.
They all share the building’s main structure: electricity, water, and elevators, making it cheaper and more efficient for everyone.

![](assets/virtualisation.svg)

This is virtualization:

The building = the physical server
The apartments = [[virtual-machine]]
The tenants = applications or operating systems
The building manager = the [[hypervisor]] (the software that divides the building safely)
Each virtual computer, known as a Virtual Machine (VM), acts as an independent system with its own operating system, apps, and settings, even though they all share the same physical hardware underneath.