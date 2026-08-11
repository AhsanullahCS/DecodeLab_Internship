import cv2
import numpy as np

# Class Labels
CLASSES = [
    "background", "aeroplane", "bicycle", "bird", "boat",
    "bottle", "bus", "car", "cat", "chair",
    "cow", "diningtable", "dog", "horse",
    "motorbike", "person", "pottedplant",
    "sheep", "sofa", "train", "tvmonitor"
]
# Load Model
net = cv2.dnn.readNet(
    "MobileNetSSD_deploy.prototxt",
    "MobileNetSSD_deploy.caffemodel"
)
# Load Image
image_path = "image.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Could not read '{image_path}'. Make sure file exists in directory.")

(h, w) = image.shape[:2]

# Create Blob
blob = cv2.dnn.blobFromImage(
    cv2.resize(image, (300, 300)),
    0.007843,
    (300, 300),
    127.5
)

net.setInput(blob)
detections = net.forward()

# Detections (Threshold lowered to 0.2)
detected_count = 0

for i in range(detections.shape[2]):
    confidence = detections[0, 0, i, 2]

    if confidence > 0.2:
        detected_count += 1
        idx = int(detections[0, 0, i, 1])
        
        if idx < len(CLASSES):
            label_text = CLASSES[idx]
        else:
            label_text = "object"

        box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
        (startX, startY, endX, endY) = box.astype("int")

        label = f"{label_text}: {confidence * 100:.2f}%"
        print(f"[FOUND] {label}")

        cv2.rectangle(image, (startX, startY), (endX, endY), (0, 255, 0), 2)
        y = startY - 15 if startY > 30 else startY + 15
        cv2.putText(
            image,
            label,
            (startX, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

if detected_count == 0:
    print("No objects detected above 20% confidence threshold.")

# Save copy to disk so you can inspect it even if the GUI window closes instantly
cv2.imwrite("output.jpg", image)
print("Saved result to output.jpg")

cv2.imshow("Object Detection Result", image)
cv2.waitKey(0)
cv2.destroyAllWindows()