# Module 1: The Robotic Nervous System (ROS 2)

## Chapter 2: The Architecture

Understanding the architecture of ROS 2 is crucial for developing robust and scalable robotic applications. ROS 2 is built around a distributed, peer-to-peer communication model, leveraging the Data Distribution Service (DDS) standard. This chapter will break down the key architectural components and concepts.

### Key Concepts

1.  **Nodes:** A node is an executable that performs a specific task (e.g., controlling a motor, reading sensor data, performing navigation). Nodes are typically implemented as independent programs that communicate with each other.
2.  **Topics:** Topics are named buses over which nodes exchange messages. A node can publish messages to a topic or subscribe to a topic to receive messages. This publish/subscribe model enables a decoupled design, where producers and consumers of data don't need to know about each other's existence.
3.  **Messages:** Messages are structured data types used for communication over topics. They consist of fields with specific data types (e.g., integers, floats, strings, arrays).
4.  **Services:** Services enable request/response communication between nodes. A service client sends a request to a service server and waits for a response. This is useful for functionalities that require a direct, synchronous interaction, like querying a robot's status or triggering a specific action.
5.  **Actions:** Actions are a higher-level abstraction for long-running tasks that involve feedback and cancellation capabilities. They are built on topics and services, providing a more robust way to manage complex behaviors like moving a robot to a target location or performing a manipulation task.
6.  **Parameters:** Parameters are dynamic values that configure the behavior of a node. They can be set at runtime and are useful for tuning algorithms without recompiling code.
7.  **ROS 2 Graph:** The ROS 2 Graph is a network of nodes communicating with each other using topics, services, and actions. Visualizing this graph (e.g., using `rqt_graph`) helps in understanding the data flow and overall system architecture.
8.  **DDS (Data Distribution Service):** ROS 2 uses DDS as its underlying communication middleware. DDS provides quality-of-service (QoS) policies that allow developers to control communication characteristics such as reliability, durability, and latency, which are critical for real-time robotic systems.

### Communication Patterns Summary

| Pattern         | Use Case                                  | Characteristics                                        |
| :-------------- | :---------------------------------------- | :----------------------------------------------------- |
| **Topics**      | Asynchronous, one-to-many data streaming   | Decoupled, continuous data flow (e.g., sensor data)    |
| **Services**    | Synchronous, one-to-one request/response  | Immediate feedback, specific actions (e.g., set pose) |
| **Actions**     | Asynchronous, long-running tasks with feedback | Goal-oriented, cancellable (e.g., complex navigation) |

### Workspace Structure

A typical ROS 2 workspace is organized to facilitate the building and management of packages. A workspace usually contains a `src` directory where your ROS 2 packages reside, and build artifacts are generated in `build/`, `install/`, and `log/` directories.

Understanding these architectural components will allow you to design and implement sophisticated robotic behaviors efficiently. The next chapter will guide you through a hands-on lab to put these concepts into practice using Python.