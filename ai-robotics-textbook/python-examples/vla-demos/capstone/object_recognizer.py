import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np

# --- Simulated Object Detection Model ---
class DummyObjectDetector:
    def detect(self, cv_image):
        # Simulate detecting a 'box' if the image has a certain color pattern
        # For a real model, this would involve loading a pre-trained model and running inference
        hsv = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)
        # Example: Detect red color (simple)
        lower_red = np.array([0, 100, 100])
        upper_red = np.array([10, 255, 255])
        mask = cv2.inRange(hsv, lower_red, upper_red)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        detections = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > 500: # Filter small detections
                x, y, w, h = cv2.boundingRect(cnt)
                detections.append({
                    'class': 'red_object',
                    'bbox': [x, y, w, h],
                    'confidence': 0.9
                })
        return detections

class ObjectRecognizer(Node):
    def __init__(self):
        super().__init__('object_recognizer')
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10)
        self.subscription # prevent unused variable warning
        self.bridge = CvBridge()
        self.detector = DummyObjectDetector()
        self.get_logger().info('Object Recognizer Node initialized.')

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception as e:
            self.get_logger().error(f'Error converting image: {e}')
            return

        detections = self.detector.detect(cv_image)
        if detections:
            for det in detections:
                self.get_logger().info(f"Detected {det['class']} at {det['bbox']} with confidence {det['confidence']:.2f}")
                # For visualization, draw bounding box (optional)
                x, y, w, h = det['bbox']
                cv2.rectangle(cv_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
            # cv2.imshow("Object Detections", cv_image)
            # cv2.waitKey(1)
        else:
            self.get_logger().info("No objects detected.")

def main(args=None):
    rclpy.init(args=args)
    object_recognizer = ObjectRecognizer()
    rclpy.spin(object_recognizer)
    object_recognizer.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    # Note: This requires OpenCV and cv_bridge. Install with:
    # pip install opencv-python
    # sudo apt-get install ros-foxy-cv-bridge (or equivalent for your ROS 2 dist)
    # This also requires a /camera/image_raw topic publishing sensor_msgs/Image messages.
    main()
