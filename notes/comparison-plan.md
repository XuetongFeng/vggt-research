# Comparison Plan

VGGT should be compared as a spatial geometry model rather than only as a depth estimator.

## Models to Compare

| Model | Role |
| --- | --- |
| Depth Pro | Single-image metric depth and focal length prediction |
| Depth Anything V2 | Robust relative depth foundation model |
| Metric3D | Single-image metric depth and normals |
| UniDepth | Single-image metric depth and camera-aware prediction |
| DUSt3R / MASt3R style systems | Dense stereo and multi-view geometry baseline |
| COLMAP | Classical structure-from-motion baseline |

## Comparison Axes

- Single-image geometry quality.
- Multi-view reconstruction quality.
- Camera pose and intrinsics quality.
- Depth/point-map consistency.
- Track stability.
- Runtime and memory.
- Downstream compatibility with COLMAP, NeRF, and Gaussian splatting workflows.

## Scene Buckets

- Single-object tabletop scenes.
- Indoor rooms.
- Outdoor buildings.
- Casual phone photo sequences.
- Textureless or reflective scenes.
- Dynamic scenes with people or moving objects.

## Expected Outcome

VGGT should become the bridge between the depth-only repositories and a broader spatial intelligence portfolio. Depth Pro and Metric3D are strong single-image metric baselines; VGGT should be evaluated when camera geometry, multi-view consistency, and scene-level reconstruction matter.

