import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import speech_recognition as sr
import threading

class VoiceCommandRecognizer(Node):
    def __init__(self):
        super().__init__('voice_command_recognizer')
        self.publisher_ = self.create_publisher(String, 'voice_commands', 10)
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.running = False
        self.listen_thread = None
        self.get_logger().info('Voice Command Recognizer Node initialized.')

    def start_listening(self):
        self.running = True
        self.listen_thread = threading.Thread(target=self._listen_loop)
        self.listen_thread.start()
        self.get_logger().info("Listening for voice commands...")

    def stop_listening(self):
        self.running = False
        if self.listen_thread and self.listen_thread.is_alive():
            self.listen_thread.join()
        self.get_logger().info("Stopped listening.")

    def _listen_loop(self):
        while self.running:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)
                self.get_logger().info("Say something!")
                try:
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                except sr.WaitTimeoutError:
                    self.get_logger().info("No speech detected.")
                    continue

            try:
                command = self.recognizer.recognize_google(audio)
                self.get_logger().info(f"You said: \"{command}\"")
                msg = String()
                msg.data = command
                self.publisher_.publish(msg)
            except sr.UnknownValueError:
                self.get_logger().info("Google Speech Recognition could not understand audio")
            except sr.RequestError as e:
                self.get_logger().error(f"Could not request results from Google Speech Recognition service; {e}")
            except Exception as e:
                self.get_logger().error(f"An unexpected error occurred: {e}")

def main(args=None):
    rclpy.init(args=args)
    voice_recognizer = VoiceCommandRecognizer()
    voice_recognizer.start_listening()
    try:
        rclpy.spin(voice_recognizer)
    except KeyboardInterrupt:
        pass
    finally:
        voice_recognizer.stop_listening()
        voice_recognizer.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    # Note: For this script to run, you need to install SpeechRecognition and PyAudio
    # pip install SpeechRecognition PyAudio
    # On Linux, you might also need: sudo apt-get install portaudio19-dev python3-pyaudio
    # This is a basic example and requires a working microphone.
    main()
