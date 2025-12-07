# Module 1: The Robotic Nervous System (ROS 2)

Welcome to Module 1, where you will explore the fundamentals of ROS 2 and its architecture. This module provides a comprehensive introduction to building robotic applications with ROS 2.

## Introduction

This section introduces the foundational concepts of ROS 2, its purpose, and its role in modern robotics.

### What is ROS 2?

ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It's a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behaviors across a wide variety of robotic platforms.

Key characteristics of ROS 2:
- **Distributed**: Designed for distributed systems, allowing components to run on different machines.
- **Real-time**: Improved support for real-time control, crucial for many robotics applications.
- **Quality of Service (QoS)**: Configurable policies for communication reliability, durability, and latency.
- **Security**: Enhanced security features with authentication, authorization, and encryption.
- **Multi-platform**: Supports Linux, Windows, and macOS.

### Why ROS 2?

Developing robotic applications can be incredibly complex, involving:
- **Hardware Abstraction**: Interacting with various sensors and actuators.
- **Concurrency**: Managing multiple processes and threads.
- **Communication**: Enabling different parts of the robot software to talk to each other.
- **Tooling**: Debugging, visualizing, and simulating robot behavior.
- **Powerful Tools**: Rviz for visualization, Gazebo for simulation, rqt for introspection.
- **Active Community**: A large and supportive community contributing to its growth and development.

In the following sections, we'll dive deeper into the core components of ROS 2 and how to use them to build intelligent robotic systems.

## Concepts

Here, you will find detailed explanations of core ROS 2 concepts such as nodes, topics, services, and actions.

### Nodes

In ROS 2, a **node** is an executable element that performs computation. Nodes are designed to be modular, with each node responsible for a specific task (e.g., controlling a motor, reading sensor data, performing path planning).

- **Modularity**: Breaking down a complex robotic system into smaller, manageable nodes makes development, testing, and debugging easier.
- **Isolation**: Nodes run as separate processes, providing fault isolation. If one node crashes, it doesn't necessarily bring down the entire robot.
- **Communication**: Nodes communicate with each other using ROS 2's inter-process communication mechanisms (topics, services, actions).

**Example**: A robot might have a node for reading camera data, another for processing images to detect objects, and a third for controlling the robot's movement based on those detections.

### Topics

**Topics** are the most common way for nodes to exchange data in a publish-subscribe messaging pattern.

- **Publisher**: A node that sends messages to a topic.
- **Subscriber**: A node that receives messages from a topic.
- **One-to-Many**: One publisher can send messages to multiple subscribers, and multiple publishers can send messages to a single topic (though this should be used carefully to avoid conflicts).
- **Asynchronous**: Communication over topics is asynchronous; publishers send messages without waiting for subscribers to acknowledge receipt.
- **Message Types**: Each topic has a defined message type, ensuring that all data sent and received on that topic adheres to a consistent structure.

**Analogy**: Think of topics like a radio station. Nodes can "tune in" (subscribe) to a station to receive broadcasts, and other nodes can "broadcast" (publish) information on that station.

### Services

**Services** are a request-response communication mechanism in ROS 2. They are used when a node needs to send a request to another node and wait for a single, synchronous response.

- **Client**: The node that sends a request to a service.
- **Server**: The node that provides the service and sends back a response.
- **Synchronous**: The client blocks and waits for the server's response.
- **Reliable**: Services guarantee delivery of both the request and the response.

**Example**: A "grasping" service might take a target object's coordinates as a request and return a boolean indicating whether the grasp was successful as a response.

### Actions

**Actions** are designed for long-running tasks that require continuous feedback and the ability to be preempted (cancelled). They build upon topics and services.

- **Goal**: The request sent to the action server (e.g., "move 5 meters forward").
- **Feedback**: Continuous updates on the progress of the action (e.g., "moved 1 meter", "moved 2 meters").
- **Result**: The final outcome when the action is complete (e.g., "successfully moved 5 meters").
- **Preemption**: The client can cancel an action that is currently in progress.

**Components**:
- **Action Client**: Sends goals to the action server and receives feedback and results.
- **Action Server**: Receives goals, provides feedback, and sends results when the task is complete.

**Example**: A "navigate to charging station" action would provide feedback on the robot's current position and allow the user to cancel the navigation if needed.

## Code Examples

### Simple ROS 2 Publisher

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        super().__init__('simple_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    simple_publisher = SimplePublisher()
    rclpy.spin(simple_publisher)
    simple_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Simple ROS 2 Subscriber

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__('simple_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    simple_subscriber = SimpleSubscriber()
    rclpy.spin(simple_subscriber)
    simple_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Exercises

### Exercise 1: Create a Simple ROS 2 Node

(Exercise description will be here)

### Exercise 2: Publish/Subscribe Demo

(Exercise description will be here)

## Summary

A concise summary of the key takeaways from this module.
