import cv2, glob, sys
import numpy as np

folder, cols, rows, sq = sys.argv[1], 9, 6, 0.025
objp = np.zeros((cols * rows, 3), np.float32)
objp[:, :2] = np.mgrid[0:cols, 0:rows].T.reshape(-1, 2) * sq

obj_pts, img_pts = [], []
for f in sorted(glob.glob(folder + "/*.jpg")):
    g = cv2.imread(f, cv2.IMREAD_GRAYSCALE)
    ok, c = cv2.findChessboardCorners(g, (cols, rows))
    if not ok:
        print("skip", f); continue
    c = cv2.cornerSubPix(g, c, (11, 11), (-1, -1),
                         (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001))
    obj_pts.append(objp); img_pts.append(c)
size = (g.shape[1], g.shape[0])          # (640, 480)
print(len(obj_pts), "images used, size", size)

K0 = np.array([[800, 0, size[0] / 2], [0, 800, size[1] / 2], [0, 0, 1]], np.float64)
flags = (cv2.CALIB_USE_INTRINSIC_GUESS | cv2.CALIB_FIX_PRINCIPAL_POINT |
         cv2.CALIB_FIX_ASPECT_RATIO | cv2.CALIB_FIX_K3)
rms, K, dist, _, _ = cv2.calibrateCamera(obj_pts, img_pts, size, K0, None, flags=flags)
print("RMS", rms); print("K =\n", K); print("dist =", dist.ravel())
np.savez("calib_fixed.npz", K=K, dist=dist)
