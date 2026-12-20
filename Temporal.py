import cv2
import os, time
os.makedirs("wins", exist_ok=True)
print(os.getcwd())
camara = cv2.VideoCapture(0)
mode = "color"

while True:
    ok, frame = camara.read()
    if not ok: break
    cv2.imshow("Reproduciendo", frame)
    k = cv2.waitKey(1) & 0xFF
    if k == ord("q"): break
    elif k == ord("s"):
        cv2.imwrite(f"wins/dia3_{int(time.time())}.png", frame)
camara.release()
cv2.destroyAllWindows()