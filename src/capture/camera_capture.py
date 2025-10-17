# src/capture/camera_capture.py
import cv2

def test_camera(index=0):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        print("❌ Unable to open camera.")
        return

    print("✅ Camera opened. Press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("⚠️ Frame not received.")
            break
        cv2.imshow("Live Feed", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    test_camera()
