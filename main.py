import os
import cv2

from enhancement import enhance_image
from detector import Detector
from heatmap import HeatmapGenerator
from congestion import CongestionAnalyzer
from motion import MotionAnalyzer


# =========================
# INITIALIZE MODULES
# =========================

detector = Detector()

heatmap_generator = HeatmapGenerator()

congestion = CongestionAnalyzer()

motion = MotionAnalyzer()


# =========================
# ALLOWED CLASSES
# =========================

allowed_classes = [

    "person",
    "car",
    "truck",
    "bus",
    "motorcycle",
    "bicycle"

]


# =========================
# IMAGE FOLDERS
# =========================

IMAGE_FOLDERS = [

    "images/traffic",
    "images/crowd",
    "images/station",
    "images/night",
    "images/market"

]


# =========================
# PROCESS IMAGES
# =========================

for IMAGE_FOLDER in IMAGE_FOLDERS:

    if not os.path.exists(IMAGE_FOLDER):

        continue

    image_files = os.listdir(
        IMAGE_FOLDER
    )

    for image_name in image_files:

        image_path = os.path.join(

            IMAGE_FOLDER,

            image_name

        )

        frame = cv2.imread(image_path)

        if frame is None:

            continue

        # =====================
        # ENHANCEMENT
        # =====================

        enhanced = enhance_image(
            frame
        )

        # =====================
        # DETECTION
        # =====================

        results = detector.detect(
            enhanced
        )

        person_count = 0

        vehicle_count = 0

        heatmap_points = []

        annotated = frame.copy()

        # =====================
        # PROCESS DETECTIONS
        # =====================

        for r in results:

            boxes = r.boxes

            for box in boxes:

                cls = int(box.cls[0])

                label = detector.model.names[cls]

                # Ignore unwanted classes
                if label not in allowed_classes:

                    continue

                confidence = float(
                    box.conf[0]
                )

                # Ignore weak detections
                if confidence < 0.20:

                    continue

                x1, y1, x2, y2 = map(

                    int,

                    box.xyxy[0]

                )

                # =================
                # CENTER POINT
                # =================

                center_x = (x1 + x2) // 2

                center_y = (y1 + y2) // 2

                # =================
                # PERSON
                # =================

                if label == "person":

                    person_count += 1

                    heatmap_points.append(

                        (center_x, center_y)

                    )

                # =================
                # VEHICLES
                # =================

                if label in [

                    "car",
                    "truck",
                    "bus",
                    "motorcycle",
                    "bicycle"

                ]:

                    vehicle_count += 1

                    heatmap_points.append(

                        (center_x, center_y)

                    )

                # =================
                # DRAW DETECTIONS
                # =================

                cv2.rectangle(

                    annotated,

                    (x1, y1),

                    (x2, y2),

                    (0,255,0),

                    2

                )

                cv2.putText(

                    annotated,

                    f"{label} {confidence:.2f}",

                    (x1, y1 - 10),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.6,

                    (0,255,0),

                    2

                )

        # =====================
        # HEATMAP
        # =====================

        heatmap = heatmap_generator.generate(

            frame.shape,

            heatmap_points

        )

        # =====================
        # MOTION ANALYSIS
        # =====================

        motion_intensity = motion.calculate(
            frame
        )

        # =====================
        # CONGESTION ANALYSIS
        # =====================

        score, status = congestion.calculate(

            person_count,

            vehicle_count,

            motion_intensity

        )

        # =====================
        # DISPLAY TEXT
        # =====================

        cv2.putText(

            annotated,

            f"People: {person_count}",

            (20, 40),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            (255,255,255),

            2

        )

        cv2.putText(

            annotated,

            f"Vehicles: {vehicle_count}",

            (20, 80),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            (255,255,255),

            2

        )

        cv2.putText(

            annotated,

            f"Status: {status}",

            (20, 120),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            (0,255,255),

            2

        )

        cv2.putText(

            annotated,

            f"Motion: {motion_intensity:.2f}",

            (20, 160),

            cv2.FONT_HERSHEY_SIMPLEX,

            1,

            (255,255,0),

            2

        )

        # =====================
        # ALERT
        # =====================

        if status == "HIGH":

            cv2.putText(

                annotated,

                "ALERT: HIGH CONGESTION",

                (20, 210),

                cv2.FONT_HERSHEY_SIMPLEX,

                1,

                (0,0,255),

                3

            )

        # =====================
        # BLEND HEATMAP
        # =====================

        blended = cv2.addWeighted(

            annotated,

            0.8,

            heatmap,

            0.2,

            0

        )

        # =====================
        # SHOW OUTPUTS
        # =====================

        cv2.imshow(

            "Crowd Surveillance",

            blended

        )

        cv2.imshow(

            "Density Heatmap",

            heatmap

        )

        # =====================
        # KEYBOARD CONTROLS
        # =====================

        key = cv2.waitKey(0)

        if key == ord('n'):

            continue

        if key == ord('q'):

            cv2.destroyAllWindows()

            exit()

cv2.destroyAllWindows()