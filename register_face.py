import cv2
import os

person_name = input("Enter person's name: ")

save_dir = f"faces/{person_name}"
os.makedirs(save_dir, exist_ok=True)

cap = cv2.VideoCapture(0)

count = 0

print("Press 's' to save an image")
print("Press 'q' to quit")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)

    if key == ord("s"):
        filename = os.path.join(save_dir, f"{count}.jpg")
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")
        count += 1

    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
