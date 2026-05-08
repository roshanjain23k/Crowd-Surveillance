from ultralytics import YOLO


class Detector:

    def __init__(self):

        # Stronger model
        self.model = YOLO("yolov8x.pt")

    def detect(self, frame):

        results = self.model(

            frame,

            conf=0.1,

            imgsz=1536,

            verbose=False

        )

        return results