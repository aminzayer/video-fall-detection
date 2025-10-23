# Fall Detection System

This project is an OpenCV-based fall detection system that analyzes video streams to identify potential fall events.

## Prerequisites

- Python 3.x
- OpenCV-Python
- NumPy

You can install the required packages using pip:

```bash
pip install opencv-python numpy
```

## How It Works

The system processes a video file by converting each frame to grayscale and applying background subtraction to isolate moving objects. It then identifies contours in the foreground and analyzes their dimensions to detect falls.

A fall is suspected when the width of the bounding box of the largest contour is greater than its height. When this condition persists for a certain number of frames, the system flags a fall event and displays a "Fall Detected" message on the video stream.

## How to Run

To run the fall detection system, use the following command:

```bash
python3 src/fall_detection.py --video /path/to/your/video.mp4
```

If you do not provide a video path, the system will use the default video located at `data/queda.mp4`.

## How to Contribute

We welcome contributions to this project. To contribute, please follow these steps:

1. Fork this repository to create a copy on your account.
2. Clone your forked repository: `git clone https://github.com/your-username/video-fall-detection.git`
3. Create a new branch for your feature or bug fix.
4. Make your changes and commit them with a clear and descriptive message.
5. Push your changes to your forked repository.
6. Create a pull request on GitHub, and we will review your contribution.

Feel free to contribute and help us improve this project!
