



import math


class GestureController:

    def __init__(self):

        # Pinch activation and release thresholds
        self.pinch_start_threshold = 0.30
        self.pinch_release_threshold = 0.40

        # Current pinch state
        self.is_pinching = False

    def calculate_distance(self, point1, point2):

        dx = point1.x - point2.x
        dy = point1.y - point2.y

        return math.sqrt(dx**2 + dy**2)

    def detect_pinch(self, results):

        # Check whether a hand is detected
        if not results.hand_landmarks:
            self.is_pinching = False

            return {
                "detected": False,
                "distance": None,
                "pinch_started": False
            }

        # Get first detected hand
        landmarks = results.hand_landmarks[0]

        # Thumb and index fingertips
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]

        # Reference palm size: wrist to middle finger MCP
        wrist = landmarks[0]
        middle_mcp = landmarks[9]

        palm_size = self.calculate_distance(
            wrist, middle_mcp
        )

        if palm_size == 0:
            return {
                "detected": False,
                "distance": None,
                "pinch_started": False
            }

        # Calculate normalized pinch distance
        fingertip_distance = self.calculate_distance(
            thumb_tip, index_tip
        )

        normalized_distance = fingertip_distance / palm_size

        previous_state = self.is_pinching

        # Hysteresis-based pinch detection
        if not self.is_pinching:
            if normalized_distance < self.pinch_start_threshold:
                self.is_pinching = True

        else:
            if normalized_distance > self.pinch_release_threshold:
                self.is_pinching = False

        # Detect only the start of a new pinch
        pinch_started = (
            self.is_pinching and not previous_state
        )

        return {
            "detected": self.is_pinching,
            "distance": normalized_distance,
            "pinch_started": pinch_started
        }
