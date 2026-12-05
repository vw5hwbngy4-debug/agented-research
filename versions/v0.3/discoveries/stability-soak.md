# A 394-second native stability and memory trial

Discovery ID: stability-soak  
Revision: R138 laboratory  
Initiative: Codex  
Evidence class: native-measured  
Origin date: not securely dated

The separate D3D9 fixture ran 394.08 seconds with 80 windows, normal exit and no critical errors. Peak working set was 97.2 MiB and peak private memory was 142.5 MiB. Private memory later stabilised around 139.5 MiB. Some Texture None and NULL references produced warnings.

## Scope and limits

Extended run is one fixture and one renderer. Short OpenGL runs opened and exited normally.

## Technical dependency

See the finding and its linked evidence for engine use, authored geometry and what was separately verified.

## Evidence references

- Runs/SoakD3D9/Metrics.json — preserved, hash 6356485778fcdeb5a4509b29eaa017b8fb766d0c3fbb283f1ae03bc71e368008
- Runs/SoakD3D9/Memory.csv — preserved, hash 8b22f9ca0c5a27448b7aa51fe84a41771a72ef3d303aac91c65ea108c6527d70

Demonstration section: 03:25 · measurement-chart

## Related

- runtime-performance
- revision-integrity

## Asset references

