from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")  # lightweight, fast model
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    results = model.predict(source=frame, conf=0.5, verbose=False)
    annotated = results[0].plot()

    cv2.imshow("Object Detection", annotated)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()