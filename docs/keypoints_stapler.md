# Keypoints: stapler

Class name (Roboflow and TF frame): `stapler`

## Object frame
- Origin: k0, the front-bottom-left corner of the flat base.
- Orientation: the stapler rests on its base on the table, the front (where the staple comes out) toward the viewer and the hinge at the back.
- x: to the right, across the width. y: toward the back, along the length. z: up from the table. (x × y = z, right-handed.)
- The points are on the base and on the top cap, so they are not coplanar.

## Keypoints (click in this order, every image)

| Keypoint | Description (what a labeller clicks) | x (m) | y (m) | z (m) |
|---|---|---|---|---|
| k0 | Front-bottom-left corner of the flat base | 0.000 | 0.000 | 0.000 |
| k1 | Front-bottom-right corner of the flat base | 0.035 | 0.000 | 0.000 |
| k2 | Front-right widest outer edge of the top black cap, where the front curve meets the right side | 0.031 | 0.016 | 0.055 |
| k3 | Front-left widest outer edge of the top black cap, where the front curve meets the left side | 0.005 | 0.016 | 0.055 |
| k4 | Back-top-left corner right above the rear silver hinge pin | 0.000 | 0.115 | 0.022 |
| k5 | Back-bottom-right outer corner of the flat base | 0.035 | 0.115 | 0.000 |

Corner rule: the cap and the rear tip are rounded, so click the outermost point of the curve, the same way every time. "Left/right" is as seen from the front.

## Raw measurements (cm)
- Length L = 11.5, width W = 3.5, height H = 5.5.
- Back (hinge) end height = 2.2.
- Top cap starts 1.6 cm behind the front of the base and spans x = 0.5 to 3.1 cm.

## Notes
- Black part on a dark background hides the base corners (k0, k1, k5). Use a lighter background and avoid glare on the chrome.
- From the left side k1, k2 and k5 are on the far side. From the right side k0, k3 and k4 are hidden. Mark hidden points as not visible, do not guess.
- The z of k2 and k3 (0.055) is the full height, but the widest edge of the cap may be a bit lower.
- Left and right are only told apart by which side the points are on, so do not use Flip augmentation.
