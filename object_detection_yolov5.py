import cv2
from ultralytics import YOLO

def run_webcam_detection():
    model = YOLO("yolov5s.pt")
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        annotated = results[0].plot()
        cv2.imshow("Webcam Detection", annotated)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC
            break

    cap.release()
    cv2.destroyAllWindows()
