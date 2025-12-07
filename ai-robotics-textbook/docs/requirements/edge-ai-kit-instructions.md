# Edge AI Kit Instructions

This document provides instructions for setting up and using the recommended Edge AI Kit for running on-device AI models and robotics applications discussed in this textbook.

## Recommended Edge AI Kit: NVIDIA Jetson Orin Nano Developer Kit

### Specifications

- **GPU**: NVIDIA Ampere architecture with 1024 CUDA cores and 32 Tensor Cores
- **CPU**: 6-core Arm Cortex-A78AE v8.2 64-bit CPU
- **Memory**: 8GB 128-bit LPDDR5
- **Storage**: 64GB eMMC 5.1 (or microSD card slot for expansion)
- **Power**: Up to 15W
- **I/O**: Multiple USB 3.2, M.2 Key E/M, DisplayPort 1.4a, HDMI 2.1, Gigabit Ethernet

## Setup Guide

### 1. Assemble the Developer Kit

- Follow the official NVIDIA Jetson Orin Nano Developer Kit Getting Started Guide to assemble the kit. This typically involves attaching the module to the carrier board and connecting peripherals.

### 2. Flash the JetPack SDK

- **Download NVIDIA SDK Manager**: Install the SDK Manager on your host PC (Ubuntu x86).
- **Connect Jetson**: Connect the Jetson Orin Nano to your host PC via USB.
- **Flash JetPack**: Use SDK Manager to flash the latest JetPack SDK onto your Jetson. This includes Ubuntu OS, CUDA Toolkit, cuDNN, TensorRT, and other NVIDIA libraries.

### 3. Initial Configuration

- **First Boot**: Complete the initial setup wizard on your Jetson, including user creation and network configuration.
- **Update System**: Open a terminal and run:
  ```bash
  sudo apt update
  sudo apt upgrade -y
  ```

## Installing ROS 2 and Isaac ROS

### 1. Install ROS 2

- Follow the official ROS 2 documentation for installing your chosen distribution (e.g., Humble Hawksbill) on Ubuntu.
- Example for Humble:
  ```bash
  sudo apt install software-properties-common
  sudo add-apt-repository universe
  sudo apt update && sudo apt install curl -y
  sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
  sudo apt update
  sudo apt install ros-humble-desktop -y # Or ros-humble-ros-base
  ```

### 2. Install NVIDIA Container Toolkit

- Required for running Isaac ROS containers:
  ```bash
  curl -fsSL https://nvidia.github.io/libnvidia-container/gpgkey | sudo gpg --dearmor -o /usr/share/keyrings/nvidia-container-toolkit-keyring.gpg
  curl -s -L https://nvidia.github.io/libnvidia-container/ubuntu20.04/libnvidia-container.list | \
    sed 's#deb https://#deb [signed-by=/usr/share/keyrings/nvidia-container-toolkit-keyring.gpg] https://#g' | \
    sudo tee /etc/apt/sources.list.d/nvidia-container-toolkit.list
  sudo apt update
  sudo apt install -y nvidia-container-toolkit
  sudo systemctl restart docker
  ```

### 3. Install Isaac ROS

- Refer to the official NVIDIA Isaac ROS documentation for installing the latest release. This typically involves cloning the Isaac ROS workspace and building packages with `colcon`.

## Important Considerations

- **Power Supply**: Use a robust power supply capable of providing sufficient power (e.g., 65W for Orin Nano Developer Kit).
- **Cooling**: Ensure adequate cooling, especially during intensive AI/robotics computations.
- **Network**: A strong Wi-Fi or Ethernet connection is essential for updates and communication with other systems.

