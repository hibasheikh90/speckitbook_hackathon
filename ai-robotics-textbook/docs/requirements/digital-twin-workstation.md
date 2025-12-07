# Digital Twin Workstation Requirements

This document outlines the recommended and minimum hardware and software specifications for a Digital Twin Workstation to effectively run the simulations and examples provided in this textbook.

## Hardware Requirements

### Recommended

- **Processor**: Intel Core i9 (10th Gen or newer) / AMD Ryzen 9 (5000 series or newer)
- **RAM**: 64 GB DDR4 (3200MHz or faster)
- **Graphics Card**: NVIDIA RTX 3080 (10GB VRAM) or equivalent / NVIDIA RTX A4000 (16GB VRAM) or newer
- **Storage**: 2TB NVMe SSD (PCIe Gen4) with at least 500GB free space
- **Operating System Drive**: Dedicated 500GB SSD

### Minimum

- **Processor**: Intel Core i7 (8th Gen or newer) / AMD Ryzen 7 (3000 series or newer)
- **RAM**: 32 GB DDR4
- **Graphics Card**: NVIDIA RTX 2060 (6GB VRAM) or equivalent / NVIDIA Quadro P4000
- **Storage**: 1TB SSD with at least 200GB free space

## Software Requirements

- **Operating System**: Ubuntu 20.04 LTS (Focal Fossa) or Ubuntu 22.04 LTS (Jammy Jellyfish)
  - *Note: While Windows/macOS may run some tools, Ubuntu is highly recommended for ROS 2 and Gazebo compatibility.*
- **ROS 2**: Foxy Fitzroy or Humble Hawksbill
- **Gazebo**: Gazebo Garden (for ROS 2 Humble) or Gazebo Classic (for ROS 2 Foxy)
- **NVIDIA Drivers**: Latest proprietary NVIDIA drivers compatible with your GPU and OS version
- **Docker & NVIDIA Container Toolkit**: For containerized development environments
- **Python**: 3.8 or higher
- **Development Tools**: `git`, `colcon`, `pip`, `build-essential`

## Optional Software/Platforms

- **Unity 3D**: For high-fidelity visualizations and specific simulation tasks
- **NVIDIA Isaac Sim**: For advanced robotics simulation and synthetic data generation
- **NVIDIA Isaac ROS**: For hardware-accelerated ROS 2 packages

## Important Considerations

- **Virtualization**: If running on a VM, ensure GPU pass-through is configured for optimal performance.
- **Network**: Stable, high-bandwidth internet connection is recommended for downloading large datasets and software packages.
- **Updates**: Regularly update your OS, drivers, and robotics software components for security and performance.

