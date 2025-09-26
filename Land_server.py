# Land_server.py (Vertical Stack)
from flask import Flask, Response
import cv2
import numpy as np

# --- Parameters You Can Tune ---
CANNY_THRESHOLD_1 = 50
CANNY_THRESHOLD_2 = 150

# --- Flask App and Camera Initialization ---
app = Flask(__name__)
camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise IOError("Cannot open webcam")

# --- Generator for the COMBINED video stream ---
def generate_combined_frames():
    """
    Reads one frame and processes it in two ways (thermal and edge),
    then combines them top-and-bottom.
    """
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            # --- 1. Edge Detection Processing (Top View) ---
            gray_edge = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray_edge, CANNY_THRESHOLD_1, CANNY_THRESHOLD_2)
            edge_view = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

            # --- 2. Thermal Processing (Bottom View) ---
            thermal_frame = cv2.flip(frame, 1) # Horizontal "selfie" flip
            gray_thermal = cv2.cvtColor(thermal_frame, cv2.COLOR_BGR2GRAY)
            thermal_view = cv2.applyColorMap(gray_thermal, cv2.COLORMAP_JET)

            # --- 3. Combine the two views ---
            # THIS IS THE CHANGED LINE
            # Stack the two images vertically (top-to-bottom)
            combined_frame = np.vstack([edge_view, thermal_view])

            # --- 4. Encode and yield the final frame ---
            ret, buffer = cv2.imencode('.jpg', combined_frame)
            if not ret:
                continue
            
            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

# --- API Route for the combined feed ---
@app.route('/combined_feed')
def combined_feed():
    """Endpoint for the combined thermal and edge detection video stream."""
    return Response(generate_combined_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

# --- Main Execution Block ---
if __name__ == '__main__':
    print("Starting Flask server... Open Land.html in your browser.")
    print("Access the combined stream at http://127.0.0.1:5000/combined_feed")
    app.run(host='0.0.0.0', port=5000, debug=True)