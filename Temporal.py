import cv2
import os, time
os.makedirs("wins", exist_ok=True)
print(os.getcwd())
camara = cv2.VideoCapture(0)
mode = "color"

def gray(f):  return cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
def edges(f): return cv2.Canny(f, 100, 200)
def blur(f):  return cv2.GaussianBlur(f, (15, 15), 0)

filters = {"gray": gray, "edges": edges, "blur": blur}

while True:
    ok, frame = camara.read()
    if not ok: break
    if mode in filters:
        frame = filters[mode](frame)
    cv2.imshow("Reproduciendo", frame)
    k = cv2.waitKey(1) & 0xFF
    if k == ord("q"): break
    elif k == ord("s"):
        cv2.imwrite(f"wins/dia3_{int(time.time())}.png", frame)
    elif k == ord("g"): mode = "gray"
    elif k == ord("e"): mode = "edges"
    elif k == ord("l"): mode = "blur"
    elif k == ord("c"): mode = "color"
camara.release()
cv2.destroyAllWindows()