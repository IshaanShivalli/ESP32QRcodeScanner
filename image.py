import cv2
import numpy as np
import urllib.request

url = "http://192.168.131.221/cam.jpg"

detector = cv2.QRCodeDetector()
prev = ""

while True:
    img_resp = urllib.request.urlopen(url, timeout=5)
    img_np = np.array(
        bytearray(img_resp.read()),
        dtype=np.uint8
    )

    frame = cv2.imdecode(
        img_np,
        cv2.IMREAD_COLOR
    )

    data, points, _ = detector.detectAndDecode(frame)

    if data and data != prev:
        print("QR: ", data)
        prev = data

    cv2.imshow("ESP32 QR", frame)

    if cv2.waitKey(1) == 27:
        break

cv2.destroyAllWindows()