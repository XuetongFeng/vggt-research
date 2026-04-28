# VGGT Research

This repository is my research-oriented copy of **VGGT: Visual Geometry Grounded Transformer**, extended for spatial intelligence study.

Upstream:

- Official repository: [facebookresearch/vggt](https://github.com/facebookresearch/vggt)
- Project page: [vgg-t.github.io](https://vgg-t.github.io/)
- Paper: [VGGT: Visual Geometry Grounded Transformer](https://arxiv.org/abs/2503.11651)
- Upstream snapshot used here: `facebookresearch/vggt` commit `44b3afb`

## What I Added

The original repository provides VGGT inference, demos, package support, COLMAP export, visualization utilities, and training code. On top of that, I added:

- `docs/official-baseline.md`: concise summary of upstream capabilities and license constraints.
- `notes/spatial-intelligence.md`: notes on why VGGT is important beyond monocular depth.
- `notes/comparison-plan.md`: comparison plan against Depth Pro, Depth Anything V2, Metric3D, UniDepth, DUSt3R-style systems, and Gaussian-splatting pipelines.
- `configs/eval_manifest.example.json`: evaluation manifest for image-set reconstruction experiments.
- `scripts/validate_manifest.py`: metadata validator for the manifest.
- `UPSTREAM_README.md`: original upstream README preserved for reference.

## Why This Project

VGGT is directly aligned with spatial intelligence because it predicts multiple scene geometry attributes from one or more views:

- camera extrinsics and intrinsics;
- depth maps;
- point maps;
- 3D point tracks.

Unlike a single-image depth estimator, VGGT can connect depth to cameras, tracks, and scene-level reconstruction. This makes it a strong bridge between monocular depth, multi-view geometry, 3D reconstruction, and spatial reasoning.

## Repository Structure

```text
.
├── vggt/                         # Upstream VGGT package
├── training/                     # Upstream training code
├── docs/                         # Upstream and my documentation
├── configs/                      # My evaluation manifest template
├── notes/                        # My research notes
├── scripts/                      # My validation utilities
├── UPSTREAM_README.md            # Original upstream README
├── demo_gradio.py                # Upstream demo
├── demo_viser.py                 # Upstream 3D viewer demo
└── demo_colmap.py                # Upstream COLMAP export demo
```

## Getting Started

The upstream setup is preserved:

```bash
pip install -r requirements.txt
```

For official usage and package instructions, see [UPSTREAM_README.md](UPSTREAM_README.md) and [docs/package.md](docs/package.md).

This repository does not include pretrained weights. Follow upstream Hugging Face instructions and license requirements.

## Validate My Evaluation Manifest

```bash
python3 scripts/validate_manifest.py
```

Expected output:

```text
Validated 3 scene entries.
```

## Current Status

- Upstream VGGT code copied: done
- Upstream README preserved: done
- Spatial intelligence notes: done
- Evaluation manifest: done
- Metadata validation: done
- Local demo run: planned
- COLMAP export experiment: planned
- Comparison with monocular depth models: planned

## License and Attribution

The upstream VGGT project is governed by Meta's VGGT License preserved in [LICENSE.txt](LICENSE.txt). The upstream README notes that code and checkpoints have distinct commercial-use conditions. This repository keeps upstream attribution and adds my own research notes and evaluation scaffolding.

This is an independent research copy and is not affiliated with Meta, Oxford VGG, or the VGGT authors.

