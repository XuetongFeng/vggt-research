# Spatial Intelligence Notes

VGGT is important because it turns image collections into structured 3D scene attributes.

## Beyond Depth

Most monocular depth models predict a depth map. VGGT predicts a richer bundle:

- camera parameters;
- depth maps;
- point maps;
- 3D point tracks.

This makes it more directly useful for spatial intelligence than a depth-only model.

## Why It Matters

VGGT connects several research directions:

- monocular and multi-view depth;
- camera pose estimation;
- point cloud reconstruction;
- tracking;
- COLMAP-style geometry;
- NeRF and Gaussian splatting pipelines.

## Questions for Experiments

- How well does VGGT work from a single image compared with Depth Pro or Metric3D?
- How quickly does quality improve when more views are added?
- How accurate are camera intrinsics and extrinsics on casual phone images?
- Does COLMAP export work cleanly for downstream Gaussian splatting?
- What failure cases appear with reflective, textureless, or dynamic scenes?

