
import cv2
import time
from pathlib import Path
from gesture_controller import GestureController
from hand_tracking import HandTracker
from mouse_controller import MouseController

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Model path
MODEL_PATH = BASE_DIR / "models" / "hand_landmarker.task"


def main():

    # Check model availability
    if not MODEL_PATH.exists():
        print("Error: Hand landmark model not found!")
        return

    # Initialize webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Cannot access webcam.")
        return

    # Initialize hand tracker
    tracker = HandTracker(str(MODEL_PATH))
    gesture_controller = GestureController()
    print("AI Virtual Mouse started!")
    print("Show your hand to the camera.")
    print("Press Q to exit.")

    try:
        while True:

            success, frame = cap.read()

            if not success:
                print("Unable to read webcam frame.")
                break

            # Mirror camera feed
            frame = cv2.flip(frame, 1)

            # Generate monotonically increasing timestamp
            timestamp_ms = time.monotonic_ns() // 1_000_000

            # Detect hand
            results = tracker.detect_hands(
                frame,
                timestamp_ms
            )

            # Detect pinch gesture
            gesture_data = gesture_controller.detect_pinch(results)
           
            mouse_controller = MouseController()

            if gesture_data["pinch_started"]:
                mouse_controller.left_click()

            if gesture_data["detected"]:
                gesture_status = "PINCH DETECTED"
                gesture_color = (0, 255, 0)
            else:
                gesture_status = "NO PINCH"
                gesture_color = (0, 0, 255)

            # Display gesture status
            cv2.putText(
                frame,
                gesture_status,
                (20, 220),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                gesture_color,
                2
            )

            
            # Display normalized distance
            if gesture_data["distance"] is not None:

                distance_text = (
                    f"Pinch Distance: {gesture_data['distance']:.3f}"
                )

                cv2.putText(
                    frame,
                    distance_text,
                    (20, 255),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 0),
                    2
                )


            # Draw landmarks
            frame = tracker.draw_landmarks(
                frame,
                results
            )

            # Extract fingertip coordinates
            fingertips = tracker.get_fingertip_coordinates(
                results,
                frame.shape
            )
          
            # Control mouse using index fingertip
            if fingertips:

                index_x = fingertips["index"]["x"]
                index_y = fingertips["index"]["y"]

                height, width, _ = frame.shape

                mouse_controller.move_cursor(
                    index_x,
                    index_y,
                    width,
                    height
                )

            else:

                # Reset tracking when hand disappears
                mouse_controller.reset_tracking()


            # Display fingertip coordinates
            y_position = 120

            for finger, point in fingertips.items():

                coordinate_text = (
                    f"{finger}: X={point['x']} Y={point['y']}"
                )

                cv2.putText(
                    frame,
                    coordinate_text,
                    (20, y_position),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (255, 255, 0),
                    2
                )

                y_position += 25


            # Display detection status
            if results.hand_landmarks:
                status = "Hand Detected"
                color = (0, 255, 0)
            else:
                status = "No Hand Detected"
                color = (0, 0, 255)

            cv2.putText(
                frame,
                status,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            cv2.putText(
                frame,
                "AI Virtual Mouse",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            cv2.imshow("AI Virtual Mouse", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        # Release resources
        cap.release()
        tracker.close()
        cv2.destroyAllWindows()

        print("Application closed.")


if __name__ == "__main__":
    main()
