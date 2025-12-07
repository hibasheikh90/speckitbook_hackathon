import rclpy
from rclpy.node import Node
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from rclpy.action import ActionClient
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

class SimpleManipulatorClient(Node):
    def __init__(self):
        super().__init__('simple_manipulator_client')
        # Adjust QoS profile if needed, e.g., for real-time communication
        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )
        self._action_client = ActionClient(self, FollowJointTrajectory, 'joint_trajectory_controller/follow_joint_trajectory', qos_profile=qos_profile)
        self.get_logger().info('Simple Manipulator Client Node initialized.')

    def send_goal(self, joint_names, positions, time_from_start_sec=2.0):
        self.get_logger().info(f'Waiting for action server: joint_trajectory_controller/follow_joint_trajectory...')
        self._action_client.wait_for_server()

        goal_msg = FollowJointTrajectory.Goal()
        trajectory_msg = JointTrajectory()
        trajectory_msg.joint_names = joint_names

        point = JointTrajectoryPoint()
        point.positions = positions
        point.time_from_start.sec = int(time_from_start_sec)
        point.time_from_start.nanosec = int((time_from_start_sec - int(time_from_start_sec)) * 1e9)

        trajectory_msg.points.append(point)
        goal_msg.trajectory = trajectory_msg

        self.get_logger().info(f'Sending goal: {joint_names} to {positions}')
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
        self.get_logger().info(f'Result: {result.error_code}')
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    manipulator_client = SimpleManipulatorClient()

    # Example: Move a simulated robot arm with 2 joints to specific positions
    # These joint names and positions are placeholders. Replace with your robot's actual joints.
    joint_names = ['joint1', 'joint2']
    target_positions = [1.0, 0.5] # Radians

    manipulator_client.send_goal(joint_names, target_positions)

    rclpy.spin(manipulator_client)

if __name__ == '__main__':
    # Note: This requires a ROS 2 system with a joint_trajectory_controller action server running,
    # typically provided by a robot's moveit2 or specific hardware interface.
    main()
