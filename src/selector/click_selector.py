# src/selector/click_selector.py
import cv2

def select_point(frame):
    """Select an object in a frame by mouse click."""
    point = []

    def click_event(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            point.append((x, y))
            print(f"🟢 Selected point: {point[0]}")

    cv2.namedWindow("Select Object")
    cv2.setMouseCallback("Select Object", click_event)

    while True:
        display = frame.copy()
        if point:
            cv2.circle(display, point[0], 5, (0, 255, 0), -1)
        cv2.imshow("Select Object", display)

        if cv2.waitKey(1) & 0xFF == ord("q") or point:
            break

    cv2.destroyWindow("Select Object")
    return point[0] if point else None
    