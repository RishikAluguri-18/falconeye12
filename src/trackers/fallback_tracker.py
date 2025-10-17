# src/trackers/fallback_tracker.py
import cv2

def create_tracker(name="CSRT"):
    """Return an OpenCV tracker instance."""
    name = name.upper()
    if name == "CSRT":
        return cv2.TrackerCSRT_create()
    elif name == "KCF":
        return cv2.TrackerKCF_create()
    else:
        raise ValueError(f"Unsupported tracker: {name}")
