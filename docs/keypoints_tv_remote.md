# Keypoints: tv_remote (TCL remote)

Class name (Roboflow and TF frame): `tv_remote`

> **Status: final.** k4/k5 y-values (0.143 / 0.079) were confirmed with a ruler on 2026-12-10 (pad centre 14.3 cm, YouTube centre 7.9 cm). They replace the earlier 0.127 / 0.072, which were measured to the lower edge of the buttons, not their centres.

## Object frame
- Origin: k0, the bottom-left outer corner of the **front face** (the face with the buttons).
- Orientation: look straight at the front face with the Power end at the top.
- x: to the right, along the bottom edge. y: up the face, toward the Power end. z: out of the front face, toward the viewer. (x × y = z, right-handed.)
- All six points lie on the front face, so z = 0. Button heights above the face (1-2 mm) are ignored.

## Keypoints (click in this order, every image)

| Keypoint | Description (what a labeller clicks) | x (m) | y (m) | z (m) |
|---|---|---|---|---|
| k0 | Bottom-left outer corner of the front face (below the TCL logo, left) | 0.000 | 0.000 | 0.000 |
| k1 | Bottom-right outer corner of the front face (below the TCL logo, right) | 0.041 | 0.000 | 0.000 |
| k2 | Top-right outer corner of the front face (above the Power button) | 0.041 | 0.182 | 0.000 |
| k3 | Top-left outer corner of the front face (above the Mute button) | 0.000 | 0.182 | 0.000 |
| k4 | Centre of the small round OK circle inside the large navigation pad | 0.020 | 0.143 | 0.000 |
| k5 | Centre of the red YouTube button (right end of the Netflix / Prime Video / YouTube row) | 0.033 | 0.079 | 0.000 |

Corner rule: for the slightly rounded top corners, click the outermost point of the corner. "Left/right" is as seen when looking at the front face with the Power end at the top.

## Raw measurements (cm)
- Bottom width Wb = 4.1, top width Wt = 4.0 (treated as a rectangle of 4.1 cm; 1 mm difference is within measurement error).
- Face length L = 18.2 (repeat readings 18.3, 17.9, 18.2).
- Navigation pad: 2.1 cm from the left (2.0 used, the face midline). Ruler reading 12.7 cm up was the pad's lower edge; centre is 14.3 cm up (perspective-corrected photo, confirmed by ruler 2026-12-10).
- YouTube button: 3.3 cm from the left. Ruler reading 7.2 cm up was near the button's lower edge; centre is 7.9 cm up (perspective-corrected photo, confirmed by ruler 2026-12-10).

## Notes
- Always show the remote **front-up**: there are no keypoints on the back. Never flip it over in the demo.
- All six points are coplanar (z = 0), so PnP can jump between two mirror-image solutions (pose flip), especially when the face is seen straight on. Keep the remote tilted 20-40 deg in the demo, not flat and face-on.
- Left and right are only told apart by the face layout (Power top-right, Mute top-left, YouTube right of centre). Do not use Flip augmentation.
- Same values are in `pde3802_pose/config/objects.yaml` (single source of truth); change both together.
