# pyright: reportArgumentType=false

import cv2
import numpy as np


class MotionAnalyzer:

    def __init__(self):

        self.prev_gray = None

        # Fixed frame size
        self.width = 640

        self.height = 480

    def calculate(self, frame):

        # Resize frame
        frame = cv2.resize(

            frame,

            (self.width, self.height)

        )

        # Convert to grayscale
        gray = cv2.cvtColor(

            frame,

            cv2.COLOR_BGR2GRAY

        )

        # First frame case
        if self.prev_gray is None:

            self.prev_gray = gray

            return 0.0

        # Optical Flow
        flow = cv2.calcOpticalFlowFarneback(  # type: ignore

            self.prev_gray,
            gray,
            None,
            0.5,
            3,
            15,
            3,
            5,
            1.2,
            0
        )

        # Magnitude
        magnitude, angle = cv2.cartToPolar(

            flow[..., 0],

            flow[..., 1]

        )

        # Motion intensity
        motion_intensity = float(

            np.mean(magnitude)

        )

        # Update previous frame
        self.prev_gray = gray

        return motion_intensity