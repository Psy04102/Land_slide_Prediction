import cv2
import pytesseract
import websockets
import asyncio
import json

async def send_data():
    cap = cv2.VideoCapture(0)  # OBS Virtual Camera
    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # Convert frame to grayscale for better OCR
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Run OCR
        text = pytesseract.image_to_string(gray)

        # Send latest OCR text to website via WebSocket
        async with websockets.connect("ws://localhost:8765") as ws:
            await ws.send(json.dumps({"output": text}))

asyncio.run(send_data())
