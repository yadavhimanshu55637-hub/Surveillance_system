import cv2
import os
from datetime import datetime
from ultralytics import YOLO

# Load YOLO
model = YOLO("yolov8n.pt")

# Create screenshots folder
os.makedirs("screenshots", exist_ok=True)

cap = cv2.VideoCapture(0)

# Restricted zone (rectangle)
ZONE_X1 = 150
ZONE_Y1 = 80
ZONE_X2 = 500
ZONE_Y2 = 350

saved_ids = set()

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        classes=[0],
        conf=0.55
    )

    # Draw restricted zone
    cv2.rectangle(
        frame,
        (ZONE_X1, ZONE_Y1),
        (ZONE_X2, ZONE_Y2),
        (0, 0, 255),
        3
    )

    cv2.putText(
        frame,
        "RESTRICTED ZONE",
        (ZONE_X1, ZONE_Y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    if results[0].boxes is not None:

        for box in results[0].boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            if box.id is None:
                continue

            person_id = int(box.id[0])

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0),2)
            cv2.circle(frame, (cx, cy), 5, (255,0,0), -1)

            cv2.putText(
                frame,
                f"Person {person_id}",
                (x1, y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

            # Intrusion detection
            if (ZONE_X1 < cx < ZONE_X2) and (ZONE_Y1 < cy < ZONE_Y2):

                cv2.putText(
                    frame,
                    "INTRUSION DETECTED!",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    3
                )

                if person_id not in saved_ids:

                    saved_ids.add(person_id)

                    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".jpg"

                    cv2.imwrite(
                        f"screenshots/{filename}",
                        frame
                    )

                    print(
                        f"[ALERT] Person {person_id} entered restricted area."
                    )

    cv2.imshow("AI CCTV Surveillance", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()