
import pyautogui
import time

class MouseController:

    def __init__(self):

        # Get screen dimensions
        self.screen_width, self.screen_height = pyautogui.size()

        # Camera interaction area
        self.margin = 40

        # Lower value = faster cursor response
        self.smoothing = 1.8

        # Previous cursor position
        self.prev_x = None
        self.prev_y = None

        # Track whether hand was previously detected
        self.was_tracking = False

        self.last_click_time = 0
        self.click_cooldown = 0.35

        print("Screen resolution:",
              self.screen_width,
              self.screen_height)

    def move_cursor(self, index_x, index_y,
                    frame_width, frame_height):

        # Define active camera region
        margin = self.margin

        # Clamp fingertip coordinates to active region
        index_x = max(
            margin,
            min(index_x, frame_width - margin)
        )

        index_y = max(
            margin,
            min(index_y, frame_height - margin)
        )

        # Normalize camera coordinates
        normalized_x = (
            (index_x - margin) /
            (frame_width - 2 * margin)
        )

        normalized_y = (
            (index_y - margin) /
            (frame_height - 2 * margin)
        )

        # Map to complete screen dimensions
        target_x = normalized_x * (self.screen_width - 1)
        target_y = normalized_y * (self.screen_height - 1)

        # Synchronize with actual cursor position
        # when tracking starts or resumes
        if not self.was_tracking:

            current_position = pyautogui.position()

            self.prev_x = current_position.x
            self.prev_y = current_position.y

            self.was_tracking = True

        # Smooth movement
        current_x = self.prev_x + (
            target_x - self.prev_x
        ) / self.smoothing

        current_y = self.prev_y + (
            target_y - self.prev_y
        ) / self.smoothing

        # Keep cursor inside screen
        current_x = max(
            1,
            min(current_x, self.screen_width - 2)
        )

        current_y = max(
            1,
            min(current_y, self.screen_height - 2)
        )

        # Move cursor
        pyautogui.moveTo(
            int(current_x),
            int(current_y)
        )

        # Update previous position
        self.prev_x = current_x
        self.prev_y = current_y
    def left_click(self):
        current_time = time.monotonic()

        if current_time - self.last_click_time >= self.click_cooldown:
            pyautogui.click()
            self.last_click_time = current_time
            print("Left click!")
    def reset_tracking(self):

        # Called when hand disappears
        self.was_tracking = False
        self.prev_x = None
        self.prev_y = None
