import os
import numpy as np
from PIL import Image

def simulate_image_capture(image_path):
    """
    Simulates capturing an image from a robot's camera.
    For demonstration, it loads an image from a given path.
    """
    if not os.path.exists(image_path):
        print(f"Error: Image file not found at {image_path}")
        return None
    try:
        img = Image.open(image_path).convert('RGB')
        print(f"Simulated image capture: {image_path}")
        return np.array(img)
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return None

def preprocess_image(image_np):
    """
    Simulates image preprocessing (e.g., resizing, normalization).
    """
    if image_np is None:
        return None
    # Example: Resize to (128, 128) and normalize to [0, 1]
    img_pil = Image.fromarray(image_np)
    img_resized = img_pil.resize((128, 128))
    img_normalized = np.array(img_resized) / 255.0
    print(f"Image preprocessed to shape: {img_normalized.shape}")
    return img_normalized

def run_inference(preprocessed_image):
    """
    Simulates running an AI inference model on the preprocessed image.
    Returns dummy detection results.
    """
    if preprocessed_image is None:
        return None
    # Dummy inference result: assume detecting a 'robot' at a certain bounding box
    detection_results = {
        'objects': ['robot', 'obstacle'],
        'bboxes': [[50, 50, 100, 100], [10, 10, 30, 30]], # [x_min, y_min, x_max, y_max]
        'confidences': [0.95, 0.8]
    }
    print(f"Inference run. Detected objects: {detection_results['objects']}")
    return detection_results

def postprocess_results(detection_results):
    """
    Simulates post-processing the inference results (e.g., filtering, logging).
    """
    if detection_results is None:
        return None
    print("Post-processing results...")
    for i, obj in enumerate(detection_results['objects']):
        print(f"  - Object: {obj}, BBox: {detection_results['bboxes'][i]}, Confidence: {detection_results['confidences'][i]:.2f}")
    return "Perception pipeline completed successfully."

def main(image_path="./test_image.jpg"):
    print("Starting perception pipeline simulation...")

    # 1. Simulate image capture
    raw_image = simulate_image_capture(image_path)
    if raw_image is None: return

    # 2. Preprocess image
    preprocessed_image = preprocess_image(raw_image)
    if preprocessed_image is None: return

    # 3. Run AI inference
    detection_results = run_inference(preprocessed_image)
    if detection_results is None: return

    # 4. Post-process and utilize results
    final_output = postprocess_results(detection_results)
    print(f"Final output: {final_output}")

if __name__ == '__main__':
    # Create a dummy image for testing if it doesn't exist
    dummy_image_path = "./test_image.jpg"
    if not os.path.exists(dummy_image_path):
        try:
            dummy_img = Image.new('RGB', (200, 150), color = 'red')
            dummy_img.save(dummy_image_path)
            print(f"Created dummy image: {dummy_image_path}")
        except Exception as e:
            print(f"Could not create dummy image: {e}")
            dummy_image_path = None # Indicate that no dummy image is available

    main(dummy_image_path)
