# Official VGGT Baseline

This note separates upstream VGGT functionality from my additions.

## Upstream

- Official repository: <https://github.com/facebookresearch/vggt>
- Project page: <https://vgg-t.github.io/>
- Paper: <https://arxiv.org/abs/2503.11651>

## Official Capabilities

The official project provides:

- VGGT model code.
- Inference examples for cameras, depth maps, point maps, and tracks.
- Gradio and Viser demos.
- COLMAP export script.
- Package installation instructions.
- Training code.
- Hugging Face model loading instructions.

## Important Upstream Notes

- VGGT won the CVPR 2025 Best Paper Award.
- VGGT reconstructs key scene geometry attributes from one, a few, or many views.
- The upstream license is Meta's VGGT License, not a standard permissive open-source license.
- The upstream README says code and checkpoints have distinct commercial-use conditions.
- This repository copies the official source code snapshot for study and extension.
- This repository does not redistribute pretrained weights.

## My Additions in This Repository

- Spatial intelligence framing.
- Comparison plan against monocular and multi-view geometry models.
- Evaluation metadata format.
- Manifest validation script.
- Preserved upstream README as `UPSTREAM_README.md`.

