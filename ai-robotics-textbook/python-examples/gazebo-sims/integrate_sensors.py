#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan, Imu

class SensorIntegrator(Node):
    def __init__(self):
        super().__init__('sensor_integrator')
        self.laser_sub = self.create_subscription(
            LaserScan,
            '/laser_scan',
            self.laser_callback,
            10
        )
        self.imu_sub = self.create_subscription(
            Imu,
            '/imu_data',
            self.imu_callback,
            10
        )
        self.get_logger().info('Sensor Integrator Node has been started.')

    def laser_callback(self, msg):
        # Process LiDAR scan data
        self.get_logger().info(f'Received LaserScan data: Range at 0 degrees = {msg.ranges[0]:.2f}m')
        # Add more sophisticated processing here, e.g., obstacle detection

    def imu_callback(self, msg):
        # Process IMU data
        self.get_logger().info(f'Received IMU data: Orientation (x, y, z, w) = ({msg.orientation.x:.2f}, {msg.orientation.y:.2f}, {msg.orientation.z:.2f}, {msg.orientation.w:.2f})')
        # Add more sophisticated processing here, e.g., attitude estimation

def main(args=None):
    rclpy.init(args=args)
    sensor_integrator = SensorIntegrator()
    rclpy.spin(sensor_integrator)
    sensor_integrator.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
