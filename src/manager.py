# src/manager.py
import cv2
from trackers.siammask_tracker import SiamMaskTracker

def main():
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Unable to open camera.")
        return

    # Load SiamMask tracker
    tracker = SiamMaskTracker(
        model_path="models/SiamMask/experiments/siammask_sharp/SiamMask_DAVIS.pth"
    )
    tracker.load_model()

    # Read first frame
    ret, frame = cap.read()
    if not ret:
        print("⚠️ Could not read frame from camera.")
        return

    # Let user select the object with ROI
    bbox = cv2.selectROI("Select Object", frame, fromCenter=False, showCrosshair=True)
    cv2.destroyWindow("Select Object")

    # Initialize tracker with selected object
    tracker.init_tracker(frame, bbox)

    print("✅ Tracking started... press 'q' to exit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Update tracker
        box, mask = tracker.update(frame)

        # Draw tracked object
        if box is not None:
            cv2.polylines(frame, [cv2.int0(box).reshape(-1, 2)], True, (0, 255, 0), 2)
        cv2.imshow("SiamMask Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
