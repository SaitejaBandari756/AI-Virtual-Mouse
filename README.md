# 🖱️ AI Virtual Mouse – Hand Gesture Controlled System

An AI-powered Virtual Mouse that allows users to control their computer's mouse cursor using real-time hand gestures. The system leverages computer vision and hand tracking to detect hand landmarks and translate finger movements into mouse operations without requiring a physical mouse.

## 🚀 Features

- **Real-Time Hand Tracking:** Detects and tracks 21 hand landmarks using MediaPipe.
- **Cursor Movement:** Controls the mouse cursor by tracking index finger coordinates.
- **Smooth Cursor Control:** Applies coordinate mapping and smoothing techniques to minimize cursor jitter.
- **Mouse Click:** Performs left-click operations using pinch gestures.
- **Double Click:** Executes double-click operations through specific finger gestures.
- **Scrolling:** Supports vertical scrolling through multi-finger gestures.
- **Computer Vision:** Uses OpenCV for real-time webcam input and image processing.
- **Touch-Free Interaction:** Enables hands-free computer navigation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection and tracking |
| PyAutoGUI | Mouse movement, clicking, and scrolling |
| NumPy | Coordinate calculations and numerical operations |

## ⚙️ System Requirements

- Python 3.8+
- Working webcam
- Windows / Linux / macOS
- Internet connection for initial dependency installation

## 📂 Project Structure

```text
AI-Virtual-Mouse/
│
├── config.py       # Main application
├── gesture_controller.py
├── hand_tracking.py
├── mouse_controller.py
├── main.py
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
└── models/                # Screenshots or demo images (optional)
```

## 📥 Installation

**1. Clone the repository**

```bash
git clone https://github.com/SaitejaBandari756/AI-Virtual-Mouse
```

**2. Navigate to the project directory**

```bash
cd AI-Virtual-Mouse
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Execute the following command:

```bash
python main.py
```

Your webcam will start capturing video, and the application will detect your hand gestures to control the mouse.

Press `q` to exit the application.

## 🖐️ Gesture Controls

| Hand Gesture | Mouse Operation |
|---|---|
| Index finger extended | Move cursor |
| Index finger and thumb pinch | Left click |
| Quick pinch gesture | Double click (if implemented) |
| Multi-finger gesture | Scroll (if implemented) |

*Note: Gesture mappings may vary depending on the implementation.*

## 🧠 How It Works

1. **Video Capture:** OpenCV captures real-time video frames from the webcam.
2. **Hand Detection:** MediaPipe detects the hand and identifies 21 key landmarks.
3. **Coordinate Extraction:** The index finger landmark coordinates are extracted.
4. **Coordinate Mapping:** Hand coordinates are mapped to screen coordinates.
5. **Cursor Movement:** PyAutoGUI moves the system cursor based on the mapped coordinates.
6. **Gesture Recognition:** Finger positions and distances are analyzed to identify clicks, double clicks, and scrolling gestures.
7. **Smooth Interaction:** Coordinate smoothing helps provide stable and responsive cursor movement.

## 🔮 Future Improvements

- Support for both left and right hands.
- Improved gesture recognition using machine learning.
- Customizable gesture mappings.
- Adaptive cursor sensitivity.
- Gesture-based volume and media controls.
- Improved performance under different lighting conditions.

