# Keypoints: glasses_case

Class name (Roboflow and TF frame): `glasses_case`

> **Status: final (2026-12-14).** This front-seam layout replaces our first two designs
> (see "History" below). The point order matches the Roboflow skeleton.

## Object frame
- View: the case lid up, seen from the **front** (the side with the seam slit), held in the hand and tilted.
- Origin: k0, the left tip of the seam.
- x: to the right, along the seam. y: down, from the seam to the bottom edge. z = x × y (into the case).
- All six points are on the front face, so z = 0.

## Keypoints (click in this order, every image)

| Keypoint | Description (what a labeller clicks) | x (m) | y (m) | z (m) |
|---|---|---|---|---|
| k0 | Left tip of the seam | 0.000 | 0.000 | 0.000 |
| k1 | Left end of the slit in the seam | 0.035 | 0.000 | 0.000 |
| k2 | Right end of the slit in the seam | 0.105 | 0.000 | 0.000 |
| k3 | Right tip of the seam | 0.158 | 0.000 | 0.000 |
| k4 | Bottom edge, straight below k1 | 0.035 | 0.016 | 0.000 |
| k5 | Bottom edge, straight below k2 | 0.105 | 0.016 | 0.000 |

Hidden points (for example under a finger) are marked as not visible, never guessed.

## Raw measurements (cm)
- Length L = 15.8, width W = 6.0, height H = 3.8.
- Slit ends: 3.5 and 10.5 from the left tip.
- Seam to bottom edge: 1.6.

## Notes
- k4 and k5 are below the seam so the six points are not all on one line. With all points on one line (our first relabel), the rotation around that line cannot be found.
- The points are coplanar, so the pose can flip when seen head-on. Keep the case tilted 20-40 deg in the demo.
- Left and right are told apart only by the slit position, so do not use Flip augmentation.
- Mean re-projection error in testing: 10.1 px (accepted; limit 12 px).

## History
1. Hinge-side layout (seam apexes, back seam ends, hinge tips). Dropped: the hinge view was hard to label and nearly symmetric.
2. Front-seam relabel with k0..k3 in a different order than the table, so solvePnP got the points mixed up. Fixed by reordering the table to match the labels (no retraining needed).
