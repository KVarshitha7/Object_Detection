from object_detection_yolov5 import run_webcam_detection
from image_detection import run_image_detection

while True:
    print("\n--- OBJECT DETECTION MINI PROJECT ---")
    print("1. Image Object Detection")
    print("2. Webcam Object Detection")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        run_image_detection()
    elif choice == "2":
        run_webcam_detection()
    elif choice == "3":
        print("Exiting project...")
        break
    else:
        print("Invalid choice")
