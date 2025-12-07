import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient

class NavigationTaskClient(Node):
    def __init__(self):
        super().__init__('navigation_task_client')
        self._action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        self.get_logger().info('Navigation Task Client has been started.')

    def send_goal(self, x, y, yaw):
        self.get_logger().info(f'Waiting for "navigate_to_pose" action server...')
        self._action_client.wait_for_server()

        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        # Quaternion from Euler (Yaw only)
        # For simplicity, using a basic approximation for yaw to quaternion for demonstration
        # In a real scenario, use scipy.spatial.transform.Rotation or tf_transformations
        goal_msg.pose.pose.orientation.z = np.sin(yaw / 2.0)
        goal_msg.pose.pose.orientation.w = np.cos(yaw / 2.0)

        self.get_logger().info(f'Sending goal to position: ({x}, {y}) with yaw: {yaw}')
        self._send_goal_future = self._action_client.send_goal_async(goal_msg)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Goal reached: {result}')
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = NavigationTaskClient()

    # Example: send robot to (x=5.0, y=-2.0) with a yaw of 0 radians
    # In a real setup, these values would come from a higher-level planner or user input
    node.send_goal(5.0, -2.0, 0.0)

    rclpy.spin(node)

if __name__ == '__main__':
    # numpy is often used for quaternion calculations in robotics
    try:
        import numpy as np
    except ImportError:
        print("NumPy not found. Please install it: pip install numpy")
        exit(1)

    main()
