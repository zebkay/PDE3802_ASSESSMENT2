# Finding objects in 3D: pose estimation with a Raspberry Pi and ROS 2

PDE3802 AI in Robotics, Assessment 2 (Middlesex University), Group 14 (Pi 14).

## 1. What this project does

One Raspberry Pi camera looks at a table. A single ROS 2 node finds five everyday
objects, works out the 3D position and rotation (6-DoF pose) of each one and
publishes it as its own TF frame, so every object appears live in RViz.

- **2 objects with an ArUco marker** (notebook, phone): pose from the four marker corners with `solvePnP` (IPPE_SQUARE).
- **3 objects without a marker** (TV remote, glasses case, stapler): a YOLO11n-pose model finds the object and 6 keypoints, then `solvePnP` (SQPNP + refine) matches them to the keypoints we measured on the real object.

Every pose is checked before it is published: poses whose re-projected keypoints land more than 12 px from the detected ones are dropped, and the result is smoothed.

```
camera 640x480 ──> object_pose_node ──┬─ ArUco (DICT_4X4_50) ─> solvePnP IPPE_SQUARE ─┐
                   (ROS 2 Jazzy,      └─ YOLO11n-pose (NCNN) ──> solvePnP SQPNP ───────┤
                    Docker on the Pi)                                                  v
        calib.npz + objects.yaml ─────────────────────────────>  /tf  (one frame per object)
                                                                 /object_pose/image (debug overlay)
                                                                 RViz2 (TF + Image)
```

## 2. Team and contributions

| Member | Student ID | GitHub | Contribution |
| ------ | ---------- | ------ | ------------ |
| Anastasia Bholee | M01015673 | `anastasiabholee` | Glasses case and stapler keypoints and measurements, `objects.yaml`, Roboflow labelling, repository structure and README skeleton, presentation slides |
| Kay Angelo Bugingo | M00971312 | `redre` | / | `zebkay` | Camera calibration (RMS 0.465 px), TV remote keypoints, Pi camera and image capture, Roboflow labelling, YOLO model traing and deployment, ROS 2 package and demo, repository structure and README, presentation slides |

The commit history shows who did what.

## 3. The five objects

| # | Object | Method | ArUco id / YOLO class | Size (cm) | TF frame |
| - | ------ | ------ | --------------------- | --------- | -------- |
| 1 | Notebook | ArUco | id 0 | 19.8 x 16.1 | `notebook` |
| 2 | Phone | ArUco | id 1 | 15.2 × 7.2 × 0.6 | `phone` |
| 3 | TV remote | YOLO-pose + PnP | `tv_remote` | face 18.2 × 4.1 | `tv_remote` |
| 4 | Glasses case | YOLO-pose + PnP | `glasses_case` | 15.8 × 6.0 × 3.8 | `glasses_case` |
| 5 | Stapler | YOLO-pose + PnP | `stapler` | 11.5 × 3.5 × 5.5 | `stapler` |

Markers: `DICT_4X4_50`, printed black square measured at **58 mm** (`marker_length_m: 0.058`).
The 3D keypoint tables (origin, axes and every point in metres) are in
[`docs/keypoints_tv_remote.md`](docs/keypoints_tv_remote.md),
[`docs/keypoints_glasses_case.md`](docs/keypoints_glasses_case.md) and
[`docs/keypoints_stapler.md`](docs/keypoints_stapler.md).

## 4. Hardware and software

- Raspberry Pi with a Pi camera (`/dev/video0`), 640 × 480 at 15 fps
- ROS 2 Jazzy in the module's `ros_dev` Docker container
- Python 3, OpenCV with `cv2.aruco`, Ultralytics + NCNN for the keypoint model
- Training: Google Colab (T4 GPU)

## 5. Repository layout

```
pde3802_pose/                 ROS 2 Python package (copy to ~/ros2_ws/src/)
  pde3802_pose/
    object_pose_node.py       camera -> ArUco + YOLO-pose -> solvePnP -> one TF frame per object
    pose_utils.py             quaternions, PnP helpers, smoothing, image message
  config/objects.yaml         marker ids, frame names, 3D keypoints, thresholds (the ONLY config file)
  config/calib.npz            camera matrix and distortion loaded by the node
  launch/pose_demo.launch.py  static camera transform + node + RViz in one command
  rviz/pose_demo.rviz         RViz layout (TF + Image, Fixed Frame camera_optical_frame, 5 fps)
  models/best_ncnn_model/     trained YOLO11n-pose, NCNN export at imgsz 320
calibration/                  calibration script and result (raw photos are not stored)
tools/                        capture, calibration and offline PnP check scripts
docs/                         keypoint tables, figures, slides and demo video
```

## 6. Installation

On the Pi:

```bash
git clone https://github.com/zebkay/PDE3802_ASSESSMENT2.git
cp -r PDE3802_ASSESSMENT2/pde3802_pose ~/ros2_ws/src/
docker compose up -d                     # start the ros_dev container (after every reboot)
docker exec -it ros_dev bash
```

Inside the container:

```bash
cd /root/ros2_ws
colcon build --symlink-install --packages-select pde3802_pose
source install/setup.bash
```

## 7. Camera calibration (already done, only needed for a new camera)

1. Print a 9 × 6 inner-corner chessboard with 25 mm squares.
2. Take about 20 photos at **640 × 480** (near, far, tilted, every part of the image): `python3 tools/capture_images.py`
3. Run `python3 calibration/calib_fixed.py <photo_folder>`. It fixes the image centre, aspect ratio and k3, and writes `calib_fixed.npz`.
4. Copy the result to `pde3802_pose/config/calib.npz`.

Our result: RMS **0.465 px**, fx = fy = 990.8, cx = 320, cy = 240.
The calibration only holds for 640 × 480, so capture, training and the demo all use that size.

## 8. How to run

RViz needs the display. After every reboot or container restart, on the Pi:

```bash
docker cp ~/.Xauthority ros_dev:/root/.Xauthority
```

Then inside the container:

```bash
export XAUTHORITY=/root/.Xauthority
source /root/ros2_ws/install/setup.bash
ros2 launch pde3802_pose pose_demo.launch.py
```

Useful options:

```bash
ros2 launch pde3802_pose pose_demo.launch.py rviz:=false      # node only (faster)
ros2 run tf2_ros tf2_echo camera_optical_frame tv_remote        # print one object's pose
ros2 run tf2_tools view_frames                                  # PDF of the TF tree
```

## 9. Expected output

- RViz opens with Fixed Frame `camera_optical_frame`, a TF display with names on, and an Image display of `/object_pose/image`.
- Each visible object appears as its own named frame: `notebook`, `phone`, `tv_remote`, `glasses_case`, `stapler`, all children of `camera_optical_frame` (`camera_link -> camera_optical_frame` is static).
- The debug image shows the marker axes and the detected keypoints.
- Move an object right and its frame's x grows; move it away and z grows (optical frame: x right, y down, z forward).
- Cover an object and its frame stops updating and fades after about 2 s.
- The node runs at about 3 Hz on the Pi with RViz open (about 5 Hz without RViz).

![RViz during the demo](docs/figures/rviz_demo.png)

## 10. Results

| Measure | Result |
| ------- | ------ |
| Calibration RMS | 0.465 px |
| Distance check, remote at 0.50 m | 0.507 m (0.7 cm error) |
| Keypoint model (validation) | box mAP50 0.988, pose mAP50 0.917, pose mAP50-95 0.835 |

| Object | Mean re-projection error |
| ------ | ------------------------ |
| Notebook (ArUco) | < 1 px |
| Phone (ArUco) | < 1 px |
| TV remote | 6.9 px |
| Glasses case | 10.1 px |
| Stapler | 5.4 px |

Dataset: 333 images taken on the demo camera (single objects, mixed and background-only),
labelled in Roboflow, split 245 / 59 / 29, brightness 0 to +25 % and blur up to 1 px,
no flips (a mirrored object would swap left and right keypoints).
Model: `yolo11n-pose`, 150 epochs, imgsz 416, `fliplr=0`, patience 30; exported to NCNN at imgsz 320 so the Pi keeps up.

Demo video: https://drive.google.com/file/d/19tDEYnRsz8F-IMIvl4BrQ78EhjREqj5t/view 

Presentation slides: [`docs/PDE3802_Assessment2_Slides.pptx`](docs/PDE3802_Assessment2_Slides.pptx)

## 11. Main settings (`pde3802_pose/config/objects.yaml`)

| Setting | Value | Meaning |
| ------- | ----- | ------- |
| `aruco.dictionary` | `DICT_4X4_50` | marker family |
| `aruco.marker_length_m` | 0.058 | black square side, measured on the print |
| `keypoint_model.imgsz` | 320 | must match the NCNN export |
| `conf` / `kpt_conf` | 0.5 / 0.5 | box / keypoint confidence; at least 4 keypoints needed |
| `max_reproj_px` | 12.0 | drop poses with a larger error |
| `smoothing_alpha` | 0.3 | 1.0 = no smoothing |

## 12. Troubleshooting

| Problem | Fix |
| ------- | --- |
| RViz: `could not connect to display` / authorization error | Run `docker cp ~/.Xauthority ros_dev:/root/.Xauthority` on the Pi, then `export XAUTHORITY=/root/.Xauthority` in the container. Needed after every reboot. |
| Container not running after reboot | `docker compose up -d`. If the name is taken: `docker rm -f ros_dev` then start again. |
| `Cannot open camera` / no `/dev/video0` in the container | Check `ls /dev/video*` on the Pi and that the compose file passes the device through; close any other program using the camera. |
| ArUco object at the wrong distance | `marker_length_m` must be the measured black square (ours printed at 96 %: 58 mm, not 60 mm). Dictionary must be `DICT_4X4_50`. |
| Keypoint objects never appear | Check `keypoint_model.enabled: true`, the model path, and that `imgsz` matches the export (320). Class names must match Roboflow: `tv_remote`, `glasses_case`, `stapler`. |
| Pose flips or jumps (remote, glasses case) | Their keypoints are on one flat face. Hold them tilted 20-40°, not head-on. |
| Pose clearly wrong although keypoints look right | The order of points in `objects.yaml` must match the Roboflow skeleton order k0-k5. |
| Very slow (about 1 Hz) | RViz is the bottleneck: use the saved lean layout (TF + Image, frame rate 5), keep `image_scale` at 0.25 (set in the launch file), run only one RViz. |
| Distances wrong for every object | Camera not at 640 × 480, or wrong `calib.npz`. |
| `static_transform_publisher` ignores `--x` style options | Use the positional form or the launch file. |

## 13. Limitations and future work

- One RGB camera: distance depends on how well we measured the objects.
- The remote and glasses case keypoints are coplanar, so the pose can flip when seen head-on.
- About 3 Hz on the Pi CPU.
- Small dataset; the dark stapler and glare on chrome are harder.
- Next steps: more images in different light and backgrounds, glasses keypoints at different heights, distance tests at several ranges.

## 14. References

- Bradski, G. (2000) 'The OpenCV Library', *Dr. Dobb's Journal of Software Tools*.
- Collins, T. and Bartoli, A. (2014) 'Infinitesimal plane-based pose estimation', *IJCV*, 109(3).
- Garrido-Jurado, S. et al. (2014) 'Automatic generation and detection of highly reliable fiducial markers under occlusion', *Pattern Recognition*, 47(6).
- Jocher, G. and Qiu, J. (2024) *Ultralytics YOLO11*. https://github.com/ultralytics/ultralytics
- Maji, D. et al. (2022) 'YOLO-Pose', *CVPR Workshops*.
- Open Robotics (2026) *ROS 2 Jazzy documentation*. https://docs.ros.org/en/jazzy/
- Tencent (2017) *ncnn*. https://github.com/Tencent/ncnn
- Zhang, Z. (2000) 'A flexible new technique for camera calibration', *IEEE TPAMI*, 22(11).
