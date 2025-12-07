import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import threading
import time

# --- Simulated OpenAI Whisper (Speech-to-Text) ---
class WhisperSimulator:
    def transcribe(self, audio_input):
        print(f"[Whisper] Transcribing audio: '{audio_input}'")
        # Simulate different commands for demonstration
        if "move forward" in audio_input.lower():
            return "move robot forward"
        elif "stop" in audio_input.lower():
            return "stop robot"
        elif "turn left" in audio_input.lower():
            return "turn robot left"
        else:
            return "unknown command"

# --- Simulated LLM (Cognitive Planning) ---
class LLMSimulator:
    def plan_action(self, natural_language_command):
        print(f"[LLM] Planning for command: '{natural_language_command}'")
        # Simulate LLM translating NL command to ROS 2 action
        if "move robot forward" in natural_language_command:
            return {"action": "publish_cmd_vel", "linear_x": 0.5, "angular_z": 0.0}
        elif "stop robot" in natural_language_command:
            return {"action": "publish_cmd_vel", "linear_x": 0.0, "angular_z": 0.0}
        elif "turn robot left" in natural_language_command:
            return {"action": "publish_cmd_vel", "linear_x": 0.0, "angular_z": 0.5}
        else:
            return {"action": "log", "message": "Cannot plan for unknown command"}

# --- ROS 2 Action Execution (Simulated Robot Control) ---
class RobotController(Node):
    def __init__(self):
        super().__init__('robot_controller')
        self.cmd_vel_publisher = self.create_publisher(String, 'cmd_vel', 10)
        self.get_logger().info('Robot Controller Node initialized.')

    def execute_action(self, action_plan):
        action_type = action_plan.get("action")

        if action_type == "publish_cmd_vel":
            linear_x = action_plan.get("linear_x", 0.0)
            angular_z = action_plan.get("angular_z", 0.0)
            cmd_msg = f'linear_x: {linear_x}, angular_z: {angular_z}'
            self.cmd_vel_publisher.publish(String(data=cmd_msg))
            self.get_logger().info(f'Executing cmd_vel: {cmd_msg}')
        elif action_type == "log":
            self.get_logger().info(f'Logged message: {action_plan.get("message")}')
        else:
            self.get_logger().error(f'Unknown action type: {action_type}')

class VLASystem:
    def __init__(self, node_name='vla_system'):
        # Initialize ROS 2 for the robot controller
        rclpy.init(args=None)
        self.robot_controller = RobotController()

        self.whisper = WhisperSimulator()
        self.llm = LLMSimulator()
        self.running = False
        self.input_thread = None

        print("VLA System initialized. Type commands like 'move forward', 'turn left', 'stop', or 'exit'.")

    def process_command(self, user_audio_input):
        # 1. Speech-to-Text (Whisper)
        transcribed_text = self.whisper.transcribe(user_audio_input)
        print(f"Transcribed: '{transcribed_text}'")

        # 2. Cognitive Planning (LLM)
        action_plan = self.llm.plan_action(transcribed_text)
        print(f"Action Plan: {action_plan}")

        # 3. Robot Action Execution
        self.robot_controller.execute_action(action_plan)

    def run(self):
        self.running = True
        self.input_thread = threading.Thread(target=self._get_user_input)
        self.input_thread.start()

        # Keep the ROS 2 node spinning in the main thread
        try:
            rclpy.spin(self.robot_controller)
        except KeyboardInterrupt:
            print("Shutting down VLA System...")
        finally:
            self.running = False
            if self.input_thread and self.input_thread.is_alive():
                self.input_thread.join(timeout=1.0) # Give thread a chance to exit
            self.robot_controller.destroy_node()
            rclpy.shutdown()

    def _get_user_input(self):
        while self.running:
            try:
                user_input = input("\nEnter command (e.g., 'move forward', 'stop', 'exit'): ")
                if user_input.lower() == 'exit':
                    self.running = False
                    break
                if user_input:
                    self.process_command(user_input)
            except EOFError:
                print("EOF detected, exiting input thread.")
                self.running = False
            except Exception as e:
                print(f"An error occurred in input thread: {e}")
                self.running = False


if __name__ == '__main__':
    vla_system = VLASystem()
    vla_system.run()
