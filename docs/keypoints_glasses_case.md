# Keypoints: glasses_case

Class name (Roboflow and TF frame): `glasses_case`

## Object frame
- Origin: the left end apex of the seam (the line where the two halves meet), on the centre line of the case.
- Orientation: put the case lid up with the hinge on the far (back) side, and look at it from the front.
- x: to the right, along the length. y: from the front seam (y = 0) toward the hinge side (y = 0.060). z: up from the seam plane. (x × y = z, right-handed.)
- All six points lie on the seam, so z = 0. The lid goes 1.9 cm above the seam but that is ignored.

## Keypoints (click in this order, every image)

| Keypoint | Description (what a labeller clicks) | x (m) | y (m) | z (m) |
|---|---|---|---|---|
| k0 | Left end apex of the seam: the leftmost point where the two halves meet, on the centre line of the case | 0.000 | 0.030 | 0.000 |
| k1 | Right end apex of the seam: the rightmost point where the two halves meet, on the centre line | 0.158 | 0.030 | 0.000 |
| k2 | Front seam, right end of the straight part, where the straight edge starts to curve into the right end | 0.142 | 0.000 | 0.000 |
| k3 | Front seam, left end of the straight part, where the straight edge starts to curve into the left end | 0.022 | 0.000 | 0.000 |
| k4 | Left tip of the silver metal hinge spine (back side) | 0.045 | 0.060 | 0.000 |
| k5 | Right tip of the silver metal hinge spine (back side) | 0.120 | 0.060 | 0.000 |

Corner rule: the case has no sharp corners, so always click on the seam line itself, not on the lid. "Left/right" is as seen from the front with the hinge at the back.

## Raw measurements (cm)
- Length L = 15.8, width W = 6.0, height H = 3.8 (seam is at half height, 1.9).
- Straight part of the front seam = 12.0 (from 2.2 to 14.2 cm from the left end).
- Hinge spine tips: 4.5 cm and 12.0 cm from the left end, on the back edge.

## Notes
- Show the case lid up, with the camera at least 45 deg above the table. Lower than that, the lid hides the back seam.
- k4 and k5 (hinge tips) are only visible from the hinge side. From the front or from above, mark them as not visible.
- All points are coplanar (same seam plane), so PnP can flip when the case is seen face-on and hence it will be kept tilted in the demo.
- The two ends look the same and the hexagon pattern repeats, so left and right are only told apart by where the hinge is. Do not use Flip augmentation.
