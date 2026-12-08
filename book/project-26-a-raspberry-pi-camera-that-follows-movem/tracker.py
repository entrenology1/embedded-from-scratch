# tracker.py on the Raspberry Pi 5
import time
import cv2
import serial
from picamera2 import Picamera2

FOV_DEG = 66                     # horizontal field of view of Camera Module 3
pico = serial.Serial("/dev/ttyACM0", 115200, timeout=0)
cam = Picamera2()
cam.configure(cam.create_video_configuration(main={"size": (640, 360), "format": "RGB888"}))
cam.start()
time.sleep(1)

background = None
angle = 90.0
last_move = 0
while True:
    frame = cam.capture_array()
    gray = cv2.GaussianBlur(cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY), (21, 21), 0)
    if background is None or time.time() - last_move < 0.6:
        background = gray.astype("float")    # reset while the camera itself is turning
        continue
    cv2.accumulateWeighted(gray, background, 0.05)
    diff = cv2.absdiff(gray, cv2.convertScaleAbs(background))
    mask = cv2.dilate(cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1], None, iterations=2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    big = [c for c in contours if cv2.contourArea(c) > 1500]
    if big:
        x, y, w, h = cv2.boundingRect(max(big, key=cv2.contourArea))
        offset = (x + w / 2) / frame.shape[1] - 0.5      # -0.5 (left) to +0.5 (right)
        if abs(offset) > 0.08:                            # ignore small offsets
            angle = max(0, min(180, angle - offset * FOV_DEG))
            pico.write(("A:%.1f\n" % angle).encode())
            last_move = time.time()
            print("movement at %+.2f, turning to %.0f degrees" % (offset, angle))
