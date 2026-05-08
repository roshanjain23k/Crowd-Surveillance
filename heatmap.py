# pyright: reportArgumentType=false

import cv2
import numpy as np


class HeatmapGenerator:

    def generate(self, frame_shape, points):

        # Empty heatmap
        heatmap = np.zeros(

            (frame_shape[0], frame_shape[1]),

            dtype=np.float32

        )

        # No detections
        if len(points) == 0:

            return np.zeros(

                (frame_shape[0], frame_shape[1], 3),

                dtype=np.uint8

            )

        # Draw density regions
        for point in points:

            cv2.circle(

                heatmap,

                point,

                70,

                1,

                -1

            )

        # Smooth
        heatmap = cv2.GaussianBlur(

            heatmap,

            (91, 91),

            0

        )

        # Normalize manually
        max_value = np.max(heatmap)

        if max_value > 0:

            heatmap = (

                heatmap / max_value

            ) * 255

        # Convert type
        heatmap = heatmap.astype(np.uint8)

        # Apply color map
        heatmap_color = cv2.applyColorMap(  # type: ignore

            heatmap,

            cv2.COLORMAP_JET

        )

        return heatmap_color