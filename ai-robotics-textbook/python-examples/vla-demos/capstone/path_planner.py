import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import Odometry
from tf_transformations import euler_from_quaternion
import math

class SimplePathPlanner(Node):
    def __init__(self):
        super().__init__('simple_path_planner')
        self.odom_subscription = self.create_subscription(
            Odometry,
            '/odom',
            self.odom_callback,
            10)
        self.cmd_vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback) # 10 Hz control loop

        self.current_pose = PoseStamped()
        self.goal_pose = None
        self.linear_speed = 0.2
        self.angular_speed = 0.5
        self.at_goal_threshold = 0.1 # meters
        self.angle_threshold = 0.1 # radians

        self.get_logger().info('Simple Path Planner Node initialized.')

    def odom_callback(self, msg):
        self.current_pose.pose = msg.pose.pose

    def set_goal(self, x, y, yaw):
        goal = PoseStamped()
        goal.header.frame_id = 'odom' # Assuming planning in odometry frame
        goal.pose.position.x = x
        goal.pose.position.y = y
        # For simplicity, convert yaw to quaternion for orientation
        q = euler_from_quaternion([0, 0, yaw])
        goal.pose.orientation.z = math.sin(yaw / 2.0)
        goal.pose.orientation.w = math.cos(yaw / 2.0)
        self.goal_pose = goal
        self.get_logger().info(f'Goal set to: ({x}, {y}, {yaw})')

    def timer_callback(self):
        if self.goal_pose is None: # No goal, no movement
            return

        cmd_vel_msg = Twist()

        # Calculate distance to goal
        dx = self.goal_pose.pose.position.x - self.current_pose.pose.position.x
        dy = self.goal_pose.pose.position.y - self.current_pose.pose.position.y
        distance_to_goal = math.sqrt(dx**2 + dy**2)

        if distance_to_goal < self.at_goal_threshold:
            self.get_logger().info("Reached goal!")
            self.goal_pose = None # Clear goal
            self.cmd_vel_publisher.publish(cmd_vel_msg) # Stop robot
            return

        # Calculate desired heading (angle to goal)
        _, _, current_yaw = euler_from_quaternion([
            self.current_pose.pose.orientation.x,
            self.current_pose.pose.orientation.y,
            self.current_pose.pose.orientation.z,
            self.current_pose.pose.orientation.w
        ])

        angle_to_goal = math.atan2(dy, dx)
        angle_diff = angle_to_goal - current_yaw

        # Normalize angle_diff to be between -pi and pi
        while angle_diff > math.pi: angle_diff -= 2 * math.pi
        while angle_diff < -math.pi: angle_diff += 2 * math.pi

        if abs(angle_diff) > self.angle_threshold:
            # Rotate towards goal
            cmd_vel_msg.angular.z = self.angular_speed if angle_diff > 0 else -self.angular_speed
            cmd_vel_msg.linear.x = 0.0 # Stop linear movement while turning
        else:
            # Move towards goal
            cmd_vel_msg.linear.x = self.linear_speed
            cmd_vel_msg.angular.z = 0.0

        self.cmd_vel_publisher.publish(cmd_vel_msg)

def main(args=None):
    rclpy.init(args=args)
    path_planner = SimplePathPlanner()

    # Example: Set a goal for the robot to navigate to
    # In a real system, this would come from a higher-level planner or user command
    path_planner.set_goal(2.0, 0.0, 0.0) # Move to x=2, y=0, yaw=0

    rclpy.spin(path_planner)

    path_planner.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    # Note: This requires a ROS 2 environment with an /odom topic publishing Odometry messages
    # and a robot that subscribes to /cmd_vel Twist messages.
    # For quaternion conversions, you might need `pip install transformations` or `ros-foxy-tf-transformations`
    main()
