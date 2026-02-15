import cv2
from ultralytics import YOLO

def run_image_detection():
    model = YOLO("yolov5s.pt")

    # Read image
    image_path = "images/test1.jpg"
    img = cv2.imread(image_path)

    # Check image loaded
    if img is None:
        print("Image not found!")
        exit()

    # Perform detection
    results = model(img)

    # Draw bounding boxes
    annotated_img = results[0].plot()

    # Show image
    cv2.imshow("Image Object Detection", annotated_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
