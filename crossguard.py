
from ultralytics import YOLO
import cv2

# CROSSGUARD AI
# Smart Crossing Risk Detection System

model = YOLO("yolo11n.pt")

VIDEO_PATH = "road_video.mp4"

# COCO object classes
PERSON = 0
CAR = 2
MOTORCYCLE = 3
BUS = 5
TRUCK = 7

# Define crossing zone (change after checking your video)
ZONE = (100, 100, 500, 400)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Error: Cannot open video.")
    raise SystemExit

def inside_zone(x, y, zone):
    x1, y1, x2, y2 = zone
    return x1 <= x <= x2 and y1 <= y <= y2

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.35,
        verbose=False
    )

    pedestrians = 0
    vehicles = 0

    x1, y1, x2, y2 = ZONE
    cv2.rectangle(frame, (x1, y1), (x2, y2),
                  (255, 255, 0), 2)

    for result in results:
        if result.boxes is None:
            continue

        for box in result.boxes:
            cls = int(box.cls[0])
            bx1, by1, bx2, by2 = map(
                int, box.xyxy[0].tolist()
            )

            # Bottom-centre of object
            cx = (bx1 + bx2) // 2
            cy = by2

            if inside_zone(cx, cy, ZONE):
                if cls == PERSON:
                    pedestrians += 1
                elif cls in [CAR, MOTORCYCLE, BUS, TRUCK]:
                    vehicles += 1

    if pedestrians > 0 and vehicles > 0:
        status = "HIGH RISK"
        color = (0, 0, 255)
    elif pedestrians > 0 or vehicles > 0:
        status = "CAUTION"
        color = (0, 165, 255)
    else:
        status = "CLEAR"
        color = (0, 255, 0)

    cv2.putText(
        frame,
        status,
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        color,
        3
    )

    cv2.imshow("CROSSGUARD AI", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
