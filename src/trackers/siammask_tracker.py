import sys
from pathlib import Path
import torch
import cv2
import numpy as np

# Add SiamMask to Python path
SIAM_PATH = Path(__file__).resolve().parents[2] / "models" / "SiamMask"
sys.path.append(str(SIAM_PATH))

from tools.test import load_config, TrackerConfig
from models.custom import Custom
from utils.load_helper import load_pretrain


class SiamMaskTracker:
    def __init__(self, model_path, config_name="siammask_sharp"):
        """
        Initialize the SiamMask tracker.
        """
        self.model_path = model_path
        self.config_name = config_name
        self.tracker = None
        self.state = None

    def load_model(self):
        """
        Load SiamMask model and configuration.
        """
        print("[INFO] Loading SiamMask model...")
        config_path = SIAM_PATH / f"experiments/{self.config_name}/config_davis.json"
        cfg = load_config(str(config_path))
        self.tracker = Custom(anchors=cfg['anchors'])
        self.tracker = load_pretrain(self.tracker, str(self.model_path))
        self.tracker.eval().cuda()
        print("[INFO] SiamMask model loaded successfully.")

    def init_tracker(self, frame, bbox):
        """
        Initialize tracking on the first frame.
        """
        x, y, w, h = bbox
        target_pos = np.array([x + w / 2, y + h / 2])
        target_sz = np.array([w, h])
        self.state = self.tracker.init(frame, target_pos, target_sz)
        print("[INFO] Tracker initialized with bounding box:", bbox)

    def update(self, frame):
        """
        Update tracker with the next frame.
        """
        self.state = self.tracker.track(self.state, frame)
        mask = self.state['mask'] > self.state['p'].seg_thr
        box = self.state['ploygon'].flatten().tolist()
        return box, mask


if __name__ == "__main__":
    # For testing the tracker
    tracker = SiamMaskTracker("models/SiamMask/experiments/siammask_sharp/SiamMask_DAVIS.pth")
    tracker.load_model()

    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    bbox = cv2.selectROI("Select Object", frame, fromCenter=False, showCrosshair=True)
    tracker.init_tracker(frame, bbox)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        box, mask = tracker.update(frame)
        cv2.polylines(frame, [np.int0(np.array(box).reshape(-1, 2))], True, (0, 255, 0), 2)
        cv2.imshow("SiamMask Tracking", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
