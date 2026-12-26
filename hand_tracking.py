
import cv2
import mediapipe as mp


class HandTracker:

    def __init__(self, model_path):

        # Initialize MediaPipe Tasks
        self.BaseOptions = mp.tasks.BaseOptions
        self.HandLandmarker = mp.tasks.vision.HandLandmarker
        self.HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        self.RunningMode = mp.tasks.vision.RunningMode

        # Configure hand detection
        options = self.HandLandmarkerOptions(
            base_options=self.BaseOptions(
                model_asset_path=model_path
            ),
            running_mode=self.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6
        )

        # Create detector
        self.detector = self.HandLandmarker.create_from_options(
            options
        )

        # Hand landmark connections
        self.connections = [
            (0, 1), (1, 2), (2, 3), (3, 4),
            (0, 5), (5, 6), (6, 7), (7, 8),
            (5, 9), (9, 10), (10, 11), (11, 12),
            (9, 13), (13, 14), (14, 15), (15, 16),
            (13, 17), (17, 18), (18, 19), (19, 20),
            (0, 17)
        ]

    def detect_hands(self, frame, timestamp_ms):

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        # Create MediaPipe image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Detect hand landmarks
        results = self.detector.detect_for_video(
            mp_image,
            timestamp_ms
        )

        return results

    def draw_landmarks(self, frame, results):

        height, width, _ = frame.shape

        if results.hand_landmarks:

            for hand_landmarks in results.hand_landmarks:

                points = []

                # Convert normalized coordinates to pixels
                for landmark in hand_landmarks:

                    x = int(landmark.x * width)
                    y = int(landmark.y * height)

                    points.append((x, y))

                # Draw connections
                for start, end in self.connections:

                    cv2.line(
                        frame,
                        points[start],
                        points[end],
                        (0, 255, 0),
                        2
                    )

                # Draw all 21 landmarks
                for index, point in enumerate(points):

                    cv2.circle(
                        frame,
                        point,
                        5,
                        (0, 0, 255),
                        cv2.FILLED
                    )

                    # Display landmark number
                    cv2.putText(
                        frame,
                        str(index),
                        (point[0] + 5, point[1] - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.4,
                        (255, 255, 255),
                        1
                    )

        return frame

    def get_fingertip_coordinates(self, results, frame_shape):

        height, width = frame_shape[:2]

        # Return empty dictionary if no hand is detected
        if not results.hand_landmarks:
            return {}

        # Get landmarks of the first detected hand
        hand_landmarks = results.hand_landmarks[0]

        # Important fingertip landmark IDs
        fingertip_ids = {
            "thumb": 4,
            "index": 8,
            "middle": 12,
            "ring": 16,
            "pinky": 20
        }

        coordinates = {}

        for finger, landmark_id in fingertip_ids.items():

            landmark = hand_landmarks[landmark_id]

            # Convert normalized coordinates to pixels
            x = int(landmark.x * width)
            y = int(landmark.y * height)

            coordinates[finger] = {
                "x": x,
                "y": y
            }

        return coordinates

    def close(self):
        self.detector.close()
