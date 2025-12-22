"""
Fall detection in videos.
"""
# pylint: disable=no-member
import argparse
import time
import cv2

# Constants
FALL_THRESHOLD = 13
CONSECUTIVE_FRAMES = 2

def process_frame(frame, fgbg):
    """
    Processes a single frame to find the largest contour.
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    fgmask = fgbg.apply(gray)
    # ⚡ Bolt: Use RETR_EXTERNAL to find only outer contours for performance.
    contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    areas = [cv2.contourArea(c) for c in contours]
    max_area_index = areas.index(max(areas))
    return contours[max_area_index]

def fall_detection(video_path, display=True):
    """
    Detects falls in a video stream.

    Args:
        video_path (str): The path to the video file.
        display (bool): Whether to display the video feed.
    """
    cap = cv2.VideoCapture(video_path)
    time.sleep(2)
    fgbg = cv2.createBackgroundSubtractorMOG2()
    fall_frames = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        contour = process_frame(frame, fgbg)
        if contour is not None:
            x, y, w, h = cv2.boundingRect(contour)
            if h < w:
                fall_frames += CONSECUTIVE_FRAMES
            if fall_frames > FALL_THRESHOLD:
                if display:
                    cv2.putText(frame, 'Fall Detected', (x - 10, y - 10),
                                cv2.FONT_HERSHEY_TRIPLEX, 0.7, (0, 0, 255), 2)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
                print("Fall Detected")
            if h > w:
                fall_frames = 0
                if display:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        if display:
            cv2.imshow('video', frame)
            if cv2.waitKey(33) == 27:
                break
    cap.release()
    if display:
        cv2.destroyAllWindows()

def main():
    """
    Main function to parse arguments and run the fall detection.
    """
    parser = argparse.ArgumentParser(description='Fall detection in videos.')
    parser.add_argument('--video', type=str, default='data/queda.mp4',
                        help='Path to the video file.')
    parser.add_argument('--no-display', action='store_true',
                        help='Run in headless mode.')
    args = parser.parse_args()
    fall_detection(args.video, not args.no_display)

if __name__ == '__main__':
    main()
