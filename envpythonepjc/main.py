# Install ultralytics first:
# pip install ultralytics opencv-python

from ultralytics import YOLO
import cv2

# Load a pre-trained YOLOv8 model (nano version is lightweight)
model = YOLO("yolov8n.pt")

# Load an image
image_path = "example.jpg"   # replace with your image path
results = model(image_path)

# Show results with bounding boxes
results.show()

# If you want to process with OpenCV directly:
image = cv2.imread(image_path)
for r in results:
    for box in r.boxes:
        x1, y1, x2, y2 = box.xyxy[0].int().tolist()
        conf = box.conf[0].item()
        cls = int(box.cls[0].item())
        label = f"{model.names[cls]} {conf:.2f}"

        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(image, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

cv2.imshow("Detections", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
