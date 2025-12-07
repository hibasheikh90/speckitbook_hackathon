#!/usr/bin/env python3

import rclpy
from gazebo_msgs.srv import SpawnEntity
from geometry_msgs.msg import Pose
import os

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('spawn_humanoid')

    client = node.create_client(SpawnEntity, 'spawn_entity')

    if not client.service_is_ready():
        node.get_logger().info('waiting for spawn_entity service...')
        client.wait_for_service()

    # Get URDF file path (assuming it's in the same directory)
    urdf_path = os.path.join(os.path.dirname(__file__), 'humanoid.urdf')

    if not os.path.exists(urdf_path):
        node.get_logger().error(f'URDF file not found at: {urdf_path}')
        rclpy.shutdown()
        return

    with open(urdf_path, 'r') as f:
        urdf_xml = f.read()

    # Define initial pose for the humanoid
    initial_pose = Pose()
    initial_pose.position.x = 0.0
    initial_pose.position.y = 0.0
    initial_pose.position.z = 1.0  # Slightly above ground to avoid immediate collision

    request = SpawnEntity.Request()
    request.name = 'humanoid_robot'
    request.xml = urdf_xml
    request.robot_namespace = ''
    request.initial_pose = initial_pose
    request.reference_frame = 'world'

    node.get_logger().info(f'Sending request to spawn entity: {request.name}')
    future = client.call_async(request)
    rclpy.spin_until_future_complete(node, future)

    if future.result() is not None:
        if future.result().success:
            node.get_logger().info(f'Successfully spawned entity {request.name}')
        else:
            node.get_logger().error(f'Failed to spawn entity {request.name}: {future.result().status_message}')
    else:
        node.get_logger().error('Service call failed')

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
