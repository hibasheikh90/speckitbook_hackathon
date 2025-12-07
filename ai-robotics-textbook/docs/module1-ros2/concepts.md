---
id: concepts
title: ROS 2 Core Concepts
sidebar_label: Core Concepts
sidebar_position: 2
---

This section delves into the fundamental concepts that underpin ROS 2, providing the building blocks for understanding and developing robotic applications.

Key concepts include:

*   **Nodes:** The basic computational units in ROS 2. Each node performs a specific task, such as reading sensor data, controlling motors, or running an algorithm.
*   **Topics:** A mechanism for nodes to exchange data asynchronously. Nodes publish messages to topics, and other nodes subscribe to those topics to receive the messages.
*   **Services:** A request/reply communication mechanism for synchronous interaction between nodes. A client node sends a request to a service, and the service node processes the request and sends back a response.
*   **Actions:** A long-running, goal-oriented communication pattern used for tasks that take a significant amount of time to complete. Actions provide feedback during execution and allow for preemption.
*   **Parameters:** Dynamic configurations that can be set and retrieved by nodes at runtime, allowing for flexible adjustments without recompiling code.
*   **ROS 2 Graph:** The network of ROS 2 elements (nodes, topics, services, actions) and their connections.

Understanding these concepts is crucial for designing and implementing robust and scalable robotic systems with ROS 2.